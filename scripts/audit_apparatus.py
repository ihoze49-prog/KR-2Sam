# -*- coding: utf-8 -*-
"""Structural audit of CATSS apparatus; candidates, NOT manuscript reconstruction.
Place the exact original CATSS file in local_sources/. Core audit; no spreadsheet export.
All positions follow literal CATSS labels, including alternate numbering and special units.
"""
from pathlib import Path
import re, collections as C, hashlib, unicodedata as U
P=Path(__file__).resolve().parents[1] / "local_sources"
src=P/'10-2Sam-beta.txt'
lines=src.read_text(encoding='utf-8').splitlines()
W=['19','108','82','127','93']; mapping={'b':('19','108'),"b'":('19',),'<2b>2':('108',),'o':('82',),'c2':('127',),'e2':('93',)}
marker=re.compile(r'\((> |>|\+<|\+|~)(\d+)\)'.replace('> |',''))
lemma=re.compile(r'^@*<1([^>]+)>1(.*)$')
addition=re.compile(r'^\s*(\+<|\+)\s+<1([^>]+)>1\s+(.*)$')
sigpat=re.compile(r"<2b>2|b'|B\*|[ABMN]|[a-z][0-9]*")
black={'rell','hab','ras','uid','txt','mg','sup','bis','scr','non','liquet','lit','litt','sed','om','totum','comma'}
def parse_sig(s):
 if s in black:return None
 m=sigpat.findall(s)
 if not m or ''.join(m)!=s or len(set(m))!=len(m):return None
 return m
# Parse only simple compact sigla groups with attached markers; prefix/suffix can enclose several groups.
# Never expand rell, ranges of sigla, version names, qualifiers or mixed source spellings.
def marked_groups(s):
 toks=s.split(); hits=[]; pending=None
 for tok in toks:
  ms=list(marker.finditer(tok)); bare=marker.sub('',tok); sig=parse_sig(bare) if bare else []
  pre=ms[0].group(0) if ms and ms[0].start()==0 else None
  post=ms[-1].group(0) if ms and ms[-1].end()==len(tok) else None
  # one marker only with no attached sigla is not both ends
  if not bare and len(ms)==1:post=None
  valid=sig is not None and len(ms)<=2 and (not ms or (pre or post)) and (not (pre and post) or pre==post)
  if not valid:pending=None;continue
  if pre:
   pending=(pre,list(sig))
   if post: hits.append((pre,pending[1]));pending=None
  elif post:
   if pending and pending[0]==post:hits.append((post,pending[1]+sig));pending=None
   else:hits.append((post,list(sig)));pending=None
  elif pending:pending[1].extend(sig)
 return hits
# Freeze syntax regressions before running corpus.
assert marked_groups('(~2)oc2e2 b(~2)')==[('(~2)',['o','c2','e2','b'])]
assert marked_groups("b'(>17)")==[('(>17)',["b'"])]
assert marked_groups('(+<5)bgozc2e2(+<5)')==[('(+<5)',['b','g','o','z','c2','e2'])]
assert marked_groups('a2(~2) (~2)boc2e2(~2)')==[('(~2)',['a2']),('(~2)',['b','o','c2','e2'])]
assert marked_groups('B-M(~1)')==[]
assert marked_groups('(~1)MN rell OA(~1)')==[]
# All chapter and verse markers preserved, not limited to exact ~xN / ~yN forms.
ch='';v='';chraw='';vraw='';rid=0;anchor=0;markers=[];inventory=[];evidence=[];rell=[];heads={};byhead=C.defaultdict(list);counts=C.Counter()
for n,l in enumerate(lines,1):
 m=re.match(r'^~x(\d+)',l)
 if m:
  ch=m[1];chraw=l;v='';vraw='';anchor=0;markers.append([n,'chapter',ch,'',l,'special unit' if ch in ('40','41') else 'complex heading' if l!=f'~x{ch}' else 'ordinary']);continue
 m=re.match(r'^~y(\d+)',l)
 if m:
  v=m[1];vraw=l;anchor=0;markers.append([n,'verse',ch,v,l,'complex heading' if l!=f'~y{v}' else 'ordinary'])
 h=lemma.match(l); a=addition.match(l); word=''; direction='other';body=''
 if h:
  rid+=1;anchor=rid;word=h[1];heads[rid]=(n,ch,v,word);byhead[rid].append(n);counts[ch,'lemma']+=bool(re.search('[A-Z]',word))
  rest=h[2]
  if ']' in rest and rest.split(']',1)[1].strip().startswith('>'):
   direction='original position';body=rest.split(']',1)[1].strip()[1:].strip()
 elif a: direction='pre-lemma addition' if a[1]=='+<' else 'post-lemma addition';word=a[2];body=a[3]
 if anchor and not h:byhead[anchor].append(n)
 if re.search(r'\brell\b',l):rell.append([n,ch,v,chraw,vraw,heads.get(anchor,('','','',''))[0],l,'unresolved: check witness universe, lacunae, explicit exceptions and edition coverage'])
 rawmarkers=marker.findall(l)
 if not rawmarkers:continue
 gs=marked_groups(body) if direction!='other' else []
 matched=set();target=set()
 for mark,sig in gs:
  op,num=marker.fullmatch(mark).groups(); num=int(num); matched.add(mark)
  allowed=(op=='>' and direction=='original position') or (op in ('+','+<') and direction==('pre-lemma addition' if op=='+<' else 'post-lemma addition')) or (op=='~' and direction in ('original position','pre-lemma addition','post-lemma addition'))
  if not allowed:continue
  for w in sorted({x for t in sig for x in mapping.get(t,())},key=W.index):
   target.add(w);evidence.append([n,ch,v,anchor,direction,op,num,w,word,' '.join(sig),l])
 kinds=','.join(sorted({op+num for op,num in rawmarkers}));inventory.append([n,ch,v,chraw,vraw,direction,kinds,','.join(sorted(target,key=W.index)),len(gs),l,'target witness structural candidate' if target else 'unexpanded / other witness / complex'])
# Group repeated scope labels as candidate blocks. Omission can cross verses, not chapters.
def normbeta(x):return ''.join(re.findall('[A-Z]',x))
groups=C.defaultdict(list)
for x in evidence:
 n,ch,v,anchor,d,op,k,w,word,sig,l=x
 key=(ch,w,op,k) if op=='>' else (ch,v,w,op,k)
 groups[key].append(x)
blocks=[]
def block(ch,vs,w,op,k,old,new,status,why):
 old=sorted(old,key=lambda x:x[0]);new=sorted(new,key=lambda x:x[0]);allx=old+new
 def raw(xs):return ' '.join(x[8] for x in xs)
 def refs(xs):return ', '.join(str(x[0]) for x in xs)
 blocks.append([f'G{len(blocks)+1:04d}',ch,vs,w,op,k,len(old),len(new),sum(bool(normbeta(x[8])) for x in old),sum(bool(normbeta(x[8])) for x in new),refs(old),refs(new),raw(old),raw(new),status,why])
for key,xs in sorted(groups.items(),key=lambda z:min(x[0] for x in z[1])):
 ch=key[0];w=xs[0][7];op=xs[0][5];k=xs[0][6]; xs=sorted(xs,key=lambda x:x[0])
 if op in ('>','+','+<'):
  runs=[]
  for x in xs:
   # omission: contiguous CATSS head records; addition: consecutive apparatus lines at same anchor.
   adj=bool(runs) and (x[3]==runs[-1][-1][3]+1 if op=='>' else x[0]==runs[-1][-1][0]+1 and x[3]==runs[-1][-1][3])
   if not adj:runs.append([])
   runs[-1].append(x)
  for run in runs:
   ok=len(run)==k; vs=run[0][2] if run[0][2]==run[-1][2] else run[0][2]+'–'+run[-1][2]
   block(ch,vs,w,op,k,run if op=='>' else [],run if op!='>' else [],'structurally linked' if ok else 'unresolved','marker count and contiguous record count agree (including punctuation); edition check separate' if ok else 'span count or continuity mismatch; linking needed')
 else:
  old=[x for x in xs if x[4]=='original position'];new=[x for x in xs if x[4]!='original position'];ok=len(old)==len(new)==k and [normbeta(x[8]) for x in old]==[normbeta(x[8]) for x in new] and all(x[3] for x in old+new)
  oldcont=all(y[3]==x[3]+1 for x,y in zip(old,old[1:])); newcont=all(y[0]==x[0]+1 and y[3]==x[3] and y[4]==x[4] for x,y in zip(new,new[1:]));ok=ok and oldcont and newcont
  # No conflation of repeated marker lengths in one verse: if ambiguous, leave pending.
  block(ch,key[1],w,op,k,old,new,'structurally linked' if ok else 'unresolved','same verse and witness, count, continuity and Beta letters agree; alignment separately validated' if ok else 'uncertain original/moved counts, string, continuity or multiple events of same length')
