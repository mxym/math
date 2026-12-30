from itertools import combinations as C,combinations_with_replacement as CR,permutations as P,product
from collections import Counter
import math
from pathlib import Path
es=list(C(range(6),2));bits=sorted(range(64),key=lambda b:(b.bit_count(),b))
r0=[int((i-j)%6 not in(1,5))*3 for i,j in es]
grp=[tuple((k+s*i)%6 for i in range(6)) for k,s in product(range(6),[1,-1])]
maps=[[sum((b>>i&1)<<v[i] for i in range(6))for b in range(64)]for v in grp]
sub={a:[b for b in bits if b.bit_count()==a+2]for a in(1,2,3,4)}
DM={}
for z in range(1<<15):
 r=tuple(r0[i]+(z>>i&1)for i in range(15));d=tuple(sum(t for t,p in zip(r,es)if i in p)for i in range(6));DM.setdefault(d,[]).append(r)
def canon(c):return min(tuple(sorted([mp[b]for b in c]))for mp in maps)
def make():
 out=[]
 for S in ((4,),(3,1),(2,2),(2,1,1),(1,1,1,1)):
  saved=set();tot=0;sizes=Counter()
  for Cc in product(*[sub[s]for s in S]):
   if tuple(sorted(Cc))!=Cc and len(set(S))==1:continue
   hi=canon(Cc)
   if hi in saved:continue
   saved.add(hi)
   h=Counter(i for b in hi for i in range(6)if b>>i&1)
   rel=tuple(sum(b>>i&b>>j&1 for b in hi)for i,j in es)
   d=tuple(8-h[i]+sum(t for t,p in zip(rel,es)if i in p)for i in range(6))
   for r in DM.get(d,()):
    q=tuple(ci-ti for ci,ti in zip(r,rel))
    if min(q)<0:continue
    A=hi+tuple((1<<i|1<<j)for t,(i,j)in zip(q,es)for m in range(t))
    assert len(A)==22
    if tuple(sorted(A))!=min(tuple(sorted(mp[b]for b in A))for mp in maps if tuple(sorted(mp[b]for b in hi))==hi):continue
    tot+=1;out.append((len(S),tuple(sorted(A))));sizes[sum(t for t,(i,j)in zip(r,es)if(i-j)%6 in(1,5))]+=1
  print('partition',S,'high',len(saved),'admissible',tot,'d',sizes,flush=True)
 return out
