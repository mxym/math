#!/usr/bin/env python3
"""Check a 43-point local obstruction candidate without the search program."""
from itertools import product, combinations
from collections import Counter
from pathlib import Path
import json
assert __debug__
P=[tuple(p)for p in json.loads((Path(__file__).resolve().parent/'delta-witness.json').read_text())]
def norm(v):return tuple(next(x for x in v if x)*y%3 for y in v)
def add(u,v,t=1):return tuple((x+t*y)%3 for x,y in zip(u,v))
def dot(a,b):return sum(i*j for i,j in zip(a,b))%3
def flag(v):return ' '.join(str(i+1)for i,x in enumerate(v)if x).replace(' ','')
N=[v for v in product(range(3),repeat=6)if any(v) and norm(v)==v]
assert len(P)==len(set(P))==43 and set(P)<=set(N)
for u,v in combinations(P,2):
 assert norm(add(u,v))not in P and norm(add(u,v,-1))not in P
U=[v for v in N if flag(v)in '123 124 245 345 135 146 156 236 256 346'.split() or (all(v)and v.count(1)%2==0)]
K={v for v in U if not v[-1]}
assert len(K)==20 and K=={v for v in P if not v[-1]}
A={tuple(v[-1]*w%3 for w in v[:-1])for v in U if v[-1]}
Z={tuple(v[-1]*w%3 for w in v[:-1])for v in P if v[-1]}
assert len(A)==36 and len(Z)==23
overlaps=Counter(len(Z&{add(t,a,s)for a in A})for t in product(range(3),repeat=5)for s in (1,-1))
assert max(overlaps)<23
cuts={h:frozenset(i for i,x in enumerate(P)if dot(h,x)==0)for h in N}
solids={}
for u,v in combinations(N,2):
 J=cuts[u]&cuts[v]
 assert len(J)<=9
 if len(J)<9:continue
 assert max(len(cuts[u]),len(cuts[v]))<=18
 solids.setdefault(J,set()).update([u,v])
assert solids
for J in sorted(solids,key=lambda J:sorted(J)):
 S=solids[J]
 counts=sorted([len(cuts[v])for v in S],reverse=True)
 assert counts in ([18,18,18,16],[18,18,17,17])
 print('nine-solid indices',sorted(J),'widths',counts)
print('43-point cap; intact Delta. Max common signed overlap:',max(overlaps))
print('K counts',sorted(Counter(map(len,cuts.values())).items()))
print('nine-solids',len(solids),'none in a 19- or 20-cut')
