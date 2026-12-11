#!/usr/bin/env python3
"""Exact PG(2,3) deficit profiles through an assumed 9-solid at N=128."""
from itertools import product, combinations_with_replacement
from math import comb
P=tuple(v for v in product(range(3),repeat=3) if any(v) and next(x for x in v if x)==1)
L=tuple(tuple(int(sum(x*y for x,y in zip(u,v))%3==0) for v in P) for u in P)
assert len(P)==len(L)==13
assert len(set(L))==13 and all(sum(l)==4 for l in L)
assert all(sum(x*y for x,y in zip(a,b))==1 for i,a in enumerate(L) for b in L[:i])

from collections import Counter
V=tuple(tuple(i for i,x in enumerate(m) if x) for m in L)
rates=Counter(); ex={}
for S in combinations_with_replacement(range(13),11):
 d=[0]*13
 for i in S:d[i]+=1
 if not all(sum(d[i] for i in q)>=2 for q in V):continue
 ms=[q for q in V if sum(d[i] for i in q)==2]
 if any(sum(d[i]==0 for i in q)!=2 for q in ms):continue
 h=[sum(i in q for q in ms) for i,v in enumerate(d) if not v]
 assert h and min(h)>=1
 if max(h)>1:continue
 typ=(len(ms),tuple(sorted(Counter(d).items())))
 rates[typ]+=1;ex.setdefault(typ,d)
assert rates=={(1,((0,2),(1,11))):78,(2,((0,4),(1,7),(2,2))):702,(3,((0,6),(1,4),(2,2),(3,1))):468}
print(rates,ex,flush=True)
