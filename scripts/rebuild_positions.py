"""Rebuild retained extraction using locally obtained CATSS data.
Adapted from the retained extraction and structural audit scripts; spreadsheet exports removed.
The algorithm is unchanged; source paths and internal labels are translated.
Full reading trace is kept in memory only; public outputs contain flags and references.
"""
from pathlib import Path
from collections import Counter, defaultdict
import re,csv,hashlib
P=Path(__file__).resolve().parents[1] / "local_sources"
src=P/'10-2Sam-beta.txt'; lines=src.read_text().splitlines()
# Reuse v0.6 structural audit, without its export phase.
import runpy
ns=runpy.run_path(str(Path(__file__).with_name('audit_apparatus.py')))
W=['19','108','82','127','93']; mapping={'b':['19','108'],"b'":["19"],'<2b>2':['108'],'o':['82'],'c2':['127'],'e2':['93'],'B':['B'],'B*':['B*']}
lex=re.compile(r"(<2b>2|b'|[A-Za-z][0-9]+|B\*|[A-Za-z])((?:\([^()]*\))*)")
black={'rell','hab','ras','uid','txt','mg','sup','bis','scr','non','liquet','lit','litt','sed','om','totum','comma','ex','in','to','et'}
def witnesses(s):
 out=set()
 for t in s.split():
  if t in black or t.startswith(('O','Jos','Thdt','Eus','Chr','Anon','Or-')) or any(z in t.replace('<2b>2','') for z in ['[',']','-','?','~','/','%','>','<']):continue
  ms=list(lex.finditer(t))
  if ''.join(m.group(0) for m in ms)!=t or not all(m[1] in mapping or re.fullmatch(r'[ABMNa-z][0-9]*',m[1]) for m in ms):continue
  for m in ms:
   q,qual=m.groups()
   if not qual:out.update(mapping.get(q,[]))
 return out
assert witnesses('bz(mg)c2 Jos(uid)')=={'19','108','127'}
assert witnesses('<2b>2oc2e OL(bh)')=={'108','82','127'}
assert witnesses('B-M B(ab) B*')=={'B*'}
def norm(s):return ''.join(re.findall('[A-Z]',s))
def valid(s):return bool(re.fullmatch(r"[A-Z*()/\\=|+']+",s)) and bool(norm(s))
records=[]; ch=v=0; rec=None; ords=Counter(); markerraw=''; hrisk=False
for n,l in enumerate(lines,1):
 m=re.match(r'^~x(\d+)',l)
 if m:ch=int(m[1]);v=0;rec=None;markerraw=l;hrisk=False;continue
 m=re.match(r'^~y(\d+)',l)
 if m:v=int(m[1]);rec=None;markerraw=l;hrisk=bool(re.search(r'\]|>|\[|\?',l));continue
 m=re.match(r'^@*<1([^>]+)>1(.*)$',l)
 if m:
  bb=m[1];word=bool(norm(bb));ords[ch,v]+=int(word);rec=[ch,v,n,bb,m[2],l,[],word,markerraw,hrisk,ords[ch,v]];records.append(rec)
 elif rec is not None:rec[6].append((n,l))
scopes=defaultdict(lambda:defaultdict(set)); ids=defaultdict(list)
for b in ns['blocks']:
 if b[14]!='structurally linked' or b[4] not in ('>','~'):continue
 for n in b[10].split(', '):
  if n:scopes[int(n)][b[3]].add('∅' if b[4]=='>' else 'MOVE');ids[int(n)].append(b[0])
keys=['N','full5','strict4','relax4','strict5','relax5','screen4','screen3','move4','B_ref','B4','B3','proxy4','proxy3','possible4','possible3','conflict','complex','rell','add_any','add5']
stat=defaultdict(Counter); trace=[]; adds=[]; ordinary=[]
def votes(vals,ref):
 g=[vals['19'] if vals['19'] and vals['19']==vals['108'] else None,vals['82'],vals['127'],vals['93']]
 a=Counter(x for x in g if x and x not in ('MOVE',ref));a5=Counter(vals[w] for w in W if vals[w] and vals[w] not in ('MOVE',ref))
 return max(a.values(),default=0),max(a5.values(),default=0),g
for ch,v,n,bb,h,l,tail,word,mark,hrisk,pos in records:
 if not word:continue
 ref=norm(bb); ev=defaultdict(set);prov=defaultdict(list);ad=Counter();complex_=hrisk or not valid(bb);raw=[(n,l)]+tail;rell=any(re.search(r'\brell\b',x) for _,x in raw)
 def emit(ln,read,s):
  for w in witnesses(s):ev[w].add(read);prov[w].append(ln)
 if ']' in h:
  pre,post=h.split(']',1)
  if pre.strip() and valid(bb):emit(n,ref,pre.strip())
  if post.strip().startswith('>'):emit(n,'∅',post.strip()[1:])
  elif post.strip():complex_=True
 elif h.strip():complex_=True
 for ln,x in tail:
  if not x.strip():continue
  m=re.match(r'^\s*(:|\+<|\+)\s+<1([^>]+)>1\s+(.*)$',x)
  if m and valid(m[2]):
   if m[1]==':':emit(ln,norm(m[2]),m[3])
   else:
    ws=witnesses(m[3])&set(W)
    if ws:ad[ln]=len(ws);adds.append([ch,v,n,ln,m[1],m[2],','.join(w for w in W if w in ws),x])
  else:complex_=True
 for w,x in scopes.get(n,{}).items():ev[w].update(x);prov[w].append(n)
 if any(re.search(r'\(~|\(>|\(\+|\brell\b|\bras\b|\bnon liquet\b|\bbis scr\b|\(uid\)|\(mg\)|\(txt\)|\?',x) for _,x in raw):complex_=True
 vals={w:next(iter(ev[w])) if len(ev[w])==1 else None for w in W+['B','B*']}
 a,a5,g=votes(vals,ref);b=vals['B'];proxy=b if b and b!='MOVE' else ref if not ev['B'] else None
 # For abbreviated lemmas avoid lexical comparisons, but keep denominator and explicit omissions.
 if not valid(bb):a,a5,g=votes({w:(x if x=='∅' else None) for w,x in vals.items()},ref)
 pa=votes(vals,proxy)[0] if proxy is not None and valid(bb) else 0;ba=votes(vals,b)[0] if b and b!='MOVE' else 0
 u=[{vals[w]} if vals[w] is not None else None for w in W];bs=u[0]&u[1] if u[0] is not None and u[1] is not None else u[0] if u[0] is not None else u[1];opts=[bs,*u[2:]];known={x for z in opts if z is not None for x in z if x not in (ref,'MOVE')};known.add('__OTHER__');possible=max(sum(z is None or x in z for z in opts) for x in known)
 d=dict(N=1,full5=int(all(vals[w] is not None for w in W)),strict4=int(a>=4),relax4=int(a>=3),strict5=int(a5>=5),relax5=int(a5>=4),screen4=int(a>=4 and not complex_),screen3=int(a>=3 and not complex_),move4=int(all(x=='MOVE' for x in g)),B_ref=int(b is not None and b!='MOVE'),B4=int(ba>=4),B3=int(ba>=3),proxy4=int(pa>=4),proxy3=int(pa>=3),possible4=int(possible>=4),possible3=int(possible>=3),conflict=int(any(len(ev[w])>1 for w in W+['B','B*'])),complex=int(complex_),rell=int(rell),add_any=len(ad),add5=sum(x==5 for x in ad.values()))
 for k in [(ch,v),(ch,None)]:stat[k].update(d)
 trace.append([ch,v,pos,n,mark,bb,ref,*[vals[w] or ('CONFLICT' if ev[w] else '?') for w in W+['B','B*']],'; '.join(w+':'+','.join(map(str,prov[w])) for w in W+['B','B*'] if prov[w]),','.join(ids[n]),*[d[k] for k in keys[1:]],l])
 if 1<=ch<=24:ordinary.append((ch,v,d))
assert stat[10,None]['N']==498
assert sum(stat[ch,None]['N'] for ch in range(1,25))==len(ordinary)
assert all(x['strict4']<=x['relax4'] and x['strict5']<=x['relax5'] for x in stat.values())

if __name__ == '__main__':
    import json
    root=P.parent
    output=P/'rebuilt_position_flags.csv'
    headers=['chapter','verse','position_in_verse','source_line','name_exclusion_flag',*keys[1:]]
    with output.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(headers)
        for x in trace:
            w.writerow([*x[:4],int(x[0]==9 and x[6]=='MEMFIBOSQE'),*x[16:16+len(keys)-1]])
    retained=root/'data'/'position_flags.csv'
    assert output.read_bytes()==retained.read_bytes(), 'Rebuilt numeric flags differ from retained deposit'
    print('PASS: all 17,911 retained flags (including 7 special positions) reproduced exactly.')
    print('CATSS SHA-256:',hashlib.sha256(src.read_bytes()).hexdigest())
