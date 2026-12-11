#!/usr/bin/env python3
"""Exact PG(2,3) quotient deficit profile for N=126 and maximum H45."""
from itertools import product
from collections import Counter
V=[v for v in product(range(3), repeat=3) if next((x for x in v if x),0)==1]
L=[tuple(i for i,v in enumerate(V) if sum(a*b for a,b in zip(u,v))%3==0) for u in V]
assert len(V)==13 and len(set(L))==13 and all(len(l)==4 for l in L)
Q=[tuple(j for j in l if j!=0) for l in L if 0 in l]
assert sorted(j for l in Q for j in l)==list(range(1,13))
C=[a for a in product(range(4),repeat=3) if sum(a)==3]
assert len(C)==10
hist=Counter()
for D in product(C,repeat=4):
 d=[0]*13
 for l,a in zip(Q,D):
  for j,b in zip(l,a):d[j]=b
 assert sum(d)==12
 if any(sum(d[j] for j in l)<3 for l in L):continue
 line=tuple(sorted(tuple(sorted(d[j] for j in l if j)) for l in L if 0 in l))
 counts=Counter(line)
 hist[line]+=1
 assert max(counts.values())>=3
assert sum(hist.values())==190
f=lambda s:tuple(sorted(tuple(map(int,t)) for t in s.split()))
assert hist=={f('003 003 003 003'):9,f('003 012 012 012'):72,f('003 111 111 111'):12,f('012 012 012 111'):72,f('012 111 111 111'):24,f('111 111 111 111'):1}
print('exact anchored quotient profiles',len(hist),sum(hist.values()),dict(hist))
