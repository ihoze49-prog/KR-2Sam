from pathlib import Path
import csv,re,collections,math,hashlib,difflib,unicodedata as U
P=Path(__file__).resolve().parents[1] / "local_sources"
W=['19','108','82','127','93']
import runpy
ns=runpy.run_path(str(Path(__file__).with_name('rebuild_positions.py')))
par=P/'12.2Sam.par'
rows=[dict(zip(['chapter','verse','position_in_verse','source_line','heading','Beta','normalized',*W,'B','B*'],r[:14])) for r in ns['trace']];vs=collections.defaultdict(list)
for r in rows:
 c,v=int(r['chapter']),int(r['verse']);
 if 1<=c<=24:vs[c,v].append(r)
def norm(s):return ''.join(re.findall('[A-Z]',s))
# Only ordinary Greek tokens; markup or ambiguous reconstructed alignments do not silently become words.
def gt(s):return [norm(t) for t in s.split() if re.fullmatch(r"[A-Z*()/\\=|'+]+",t) and norm(t)]
ps=collections.defaultdict(list); key=None
for i,l in enumerate(par.read_text().splitlines(),1):
 m=re.fullmatch(r'2Sam/K (\d+):(\d+)',l)
 if m:key=tuple(map(int,m.groups()));continue
 if key and '\t' in l:
  h,g=l.split('\t',1);ps[key].append((i,h,g))
patterns={'עבד':r'(?<![A-Z])\(BD(?:YM|Y|TY|T)?(?=/|\s|$)','צבא':r'(?<![A-Z])CB\)(?:WT)?(?=/|\s|$)','כאשר':r'(?<![A-Z])K/\)\$R(?=/|\s|$)','לפני':r'(?<![A-Z])L/PNY(?=/|\s|$)'}
# Narrow, deliberately transparent form inventory: no morphological guess from prefix alone.
forms={
 'עבד':{'DOULOS':'δοῦλος','DOULOU':'δοῦλος','DOULW':'δοῦλος','DOULON':'δοῦλος','DOULOI':'δοῦλος','DOULWN':'δοῦλος','DOULOIS':'δοῦλος','DOULOUS':'δοῦλος','PAIS':'παῖς','PAIDOS':'παῖς','PAIDI':'παῖς','PAIDA':'παῖς','PAIDES':'παῖς','PAIDWN':'παῖς','PAISI':'παῖς','PAISIN':'παῖς','PAIDAS':'παῖς','PAIDARION':'παιδάριον','PAIDARIOU':'παιδάριον','PAIDARIA':'παιδάριον','PAIDARIWN':'παιδάριον'},
 'צבא':{'DUNAMIS':'δύναμις','DUNAMIN':'δύναμις','DUNAMEWS':'δύναμις','DUNAMEI':'δύναμις','DUNAMEIS':'δύναμις','DUNAMEWN':'δύναμις','STRATIA':'στρατ-','STRATIAN':'στρατ-','STRATIAS':'στρατ-','STRATEIA':'στρατ-','STRATEIAN':'στρατ-','STRATEIAS':'στρατ-','STRATOU':'στρατ-','STRATOS':'στρατ-','STRATON':'στρατ-','STRATOPEDON':'στρατ-','ARXISTRATHGOS':'ἀρχιστράτηγος','ARXISTRATHGON':'ἀρχιστράτηγος','ARXISTRATHGOU':'ἀρχιστράτηγος'},
 'כאשר':{'KAQWS':'καθώς','KAQA':'καθά','KAQAPER':'καθάπερ','KATA':'κατά','HNIKA':'ἡνίκα','WS':'ὡς','TROPON':'ὃν τρόπον'},
 'לפני':{'ENWPION':'ἐνώπιον','EMPROSQEN':'ἔμπροσθεν','ENANTION':'ἐναντίον','ENANTIA':'ἐναντία','KATENWPION':'κατενώπιον','KATENANTI':'κατέναντι','APENANTI':'ἀπέναντι'}}
target={'עבד':'δοῦλος','צבא':'δύναμις','כאשר':'ὃν τρόπον','לפני':'ἐνώπιον'}
# Locate exact verse token sequences: only equal blocks; nonidentical verse alignment must be independently reviewed.
lex=[]; audits=[]
for key,pr in ps.items():
 base=vs.get(key,[]); a=[x['normalized'] for x in base]; b=[]; spans={}
 for i,h,g in pr:
  t=gt(g);spans[i]=(len(b),len(b)+len(t));b.extend(t)
 exact=a==b; audits.append([*key,len(a),len(b),'exact' if exact else 'deferred'])
 for i,h,g in pr:
  for f,pat in patterns.items():
   raw=h.split(' =')[0];
   if not re.search(pat,raw):continue
   t=gt(g); hits=[(j,z,forms[f][z]) for j,z in enumerate(t) if z in forms[f]]
   # Exclude Obed-Edom etc; keep raw matches visible, not in lexical denominator.
   if f=='עבד' and re.search(r'\(BD \)D(?:W)?M',raw): status='proper_name_excluded'
   elif len(hits)!=1:status='unclassified_or_complex'
   elif f=='כאשר' and hits[0][1]=='TROPON' and (hits[0][0]==0 or t[hits[0][0]-1]!='ON'):status='unclassified_or_complex'
   elif not exact:status='verse_alignment_deferred'
   else:status='aligned'
   rr=None; cat=hits[0][2] if len(hits)==1 else ''; j=hits[0][0] if len(hits)==1 else -1
   if status=='aligned':rr=base[spans[i][0]+j]
   reads=[rr[w] if rr else '' for w in W]; cats=[forms[f].get(x,'?') for x in reads]
   if f=='כאשר':
    # Multiword alternative not reconstructed from one token. No directional rate for this feature.
    cats=['?']*5
   if rr and all(x!='?' for x in cats):
    if all(x==cat for x in cats): outcome='explicit_same_family'
    elif all(x!=target[f] for x in cats) and cat==target[f]:outcome='target_contrast_candidate'
    else:outcome='other_explicit_or_mixed'
   else:outcome='unresolved'
   lex.append([f,*key,i,h,g,status,cat,rr['source_line'] if rr else '',rr['Beta'] if rr else '',*reads,*cats,outcome])

# Export only coordinates and classification flags. Hebrew/Greek source strings and manuscript readings remain local.
root=P.parent
with (P/'rebuilt_lexical_candidates.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['feature','chapter','verse','alignment_source_line','classification','target_hit','catss_source_line','contrast_classification'])
    for r in lex:w.writerow([r[0],r[1],r[2],r[3],r[6],int(r[6]=='aligned' and r[7]==target[r[0]]),r[8],r[-1]])
with (P/'rebuilt_alignment_audit.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['chapter','verse','catss_tokens','alignment_tokens','status']);w.writerows(audits)
print('Lexical candidates:',len(lex),'classified:',sum(r[6]=='aligned' for r in lex))
print('Alignment:',sum(r[-1]=='exact' for r in audits),'of',len(audits))
assert (P/'rebuilt_lexical_candidates.csv').read_bytes()==(root/'data'/'lexical_candidates.csv').read_bytes(), 'Lexical metadata differs from deposit'
assert (P/'rebuilt_alignment_audit.csv').read_bytes()==(root/'data'/'alignment_audit.csv').read_bytes(), 'Alignment audit differs from deposit'
print('PASS: lexical candidate and alignment metadata reproduced exactly.')
