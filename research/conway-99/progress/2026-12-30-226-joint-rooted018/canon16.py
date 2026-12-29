from itertools import combinations
from rowgen import pairs,ix
from collections import Counter,defaultdict
import json,sys
from pathlib import Path
from functools import lru_cache
def canon(P,N,marks=()):
 color=[((P>>(j+1)&1)-(N>>(j+1)&1),1+marks.index(j) if j in marks else 0)for j in range(14)]
 A=[[0]*14 for _ in range(14)]
 for i in range(14):A[i][i^1]=3
 for (i,j),k in ix.items():A[i][j]=A[j][i]= (1 if P>>k&1 else 2 if N>>k&1 else 0)
 def refine(part):
  while True:
   new=[]
   for C in part:
    dd={}
    for i in C:
     f=tuple(sum((1<<(4*A[i][j]))for j in B)for B in part)
     dd.setdefault(f,[]).append(i)
    new.extend(tuple(dd[k])for k in sorted(dd))
   if len(new)==len(part):return new
   part=new
 def visit(part):
  nonlocal n
  n+=1
  part=refine(part); amb=[(len(B),i)for i,B in enumerate(part)if len(B)>1]
  if not amb:
   pi=[B[0]for B in part];return (tuple(color[i]for i in pi),bytes(A[i][j]for jj,j in enumerate(pi)for i in pi[:jj])),1
  siz,bl=min(amb);B=part[bl];best=None;mult=0
  for i in B:
   pp=part[:bl]+[(i,),tuple(j for j in B if j!=i)]+part[bl+1:]
   b,a=visit(pp)
   if best is None or b<best:best=b;mult=a
   elif b==best:mult+=a
  return best,mult
 C=[tuple(i for i in range(14)if color[i]==co)for co in sorted(set(color))];n=0;return visit(C)
def run():
 ss=json.loads(Path('k2-16.json').read_text());hist=Counter();entries=defaultdict(dict);fold=Counter();n=0;snap=[]
 for i,(b,c,t,P,N,m)in enumerate(ss):
  P,N,b,c=map(int,(P,N,b,c)); j=sum(bool(b&c&(1<<ix[0,h]))for h in range(2,14));x=sum(bool(b&c&(1<<(1+k)))for k in range(4,14)if k not in [t,t^1]);r=10-j-x
  if r>(j-2)*(j-3)//2: continue
  # exclude height3 multiplicity >1
  n3=0
  for v in range(14):
   if (P|N)>>(1+v)&1:continue
   h=(P>>(1+(v^1))&1)+sum(P>>k&1 for s,k in ix.items() if v in s);n3+=h==3
  if n3>1:continue
  n+=1;u,o=canon(P,N);v,d=canon(P,N,(0,2,t));entries[u][v]=(o//d,o);fold[u]+=m
  if i%250==0:print(i,len(entries),flush=True)
  snap.append((i,u,v))
  assert o%d==0
 lookup={}
 for u,row in entries.items():
  o=next(iter(row.values()))[1];kk=sum(x for x,_ in row.values());raw=168*fold[u]*o//645120;assert raw*645120==168*fold[u]*o and raw>=kk
  hist[kk]+=1;lookup[u]=[kk,raw]
 print('included',n,'total shapes',len(entries),'key histogram',hist,'raw hist',Counter(i[1]for i in lookup.values()),flush=True)
 Path('can16-ids.json').write_text(json.dumps([[i,*lookup[u],list(entries[u]).index(v)]for i,u,v in snap],separators=(',',':')))
if __name__=='__main__':run()
