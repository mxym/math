#!/usr/bin/env python3
"""Checksum for rank-38 singleton 335 half-deficit lemma."""
from itertools import combinations_with_replacement
from collections import Counter
p=7
P=((9,-9,-6,6),(-6,-6,9,9),(6,-9,6,9),(-9,6,9,6))
R=((-4,0,-13,13),(0,-4,-13,-13),(13,13,4,0),(-13,13,0,4))
def col(m):
 return [tuple(x%p for x in c)for c in zip(*m)]
def neg(v):
 return tuple(-u%p for u in v)
def proj(v):
 a=pow(next(u for u in v if u),-1,p)
 return tuple(u*a%p for u in v)
X=col(P); Y=col(R)
assert len({proj(v)for v in X+Y})==8
V=X+[neg(v)for v in X]
assert len(set(V))==8
for k in [3,4]:
 trials=0; zero=0
 for I in combinations_with_replacement(range(8),k):
  trials+=1
  S=[V[i]for i in I]
  if any(sum(col)%p for col in zip(*S)):continue
  zero+=1
  if k==3:raise AssertionError(I)
  mult=Counter(S)
  assert all(mult[v]==mult[neg(v)] for v in V)
 assert zero==(0 if k==3 else 10)
 print(f'length {k}: {trials} multisets, {zero} zero-sums, all assertions passed')
for e in range(5):
 for t in range(5-e):
  assert 50+e-t>5*(2+2*e+t)
  assert 384-16*t-8*e==8*(48-2*t-e)
from itertools import permutations
for q in range(1,7):
 G=[[q if i==j else -q for j in range(6)]for i in range(6)]
 det=0
 for pi in permutations(range(6)):
  d=(-1)**sum(pi[i]>pi[j]for i in range(6)for j in range(i+1,6))
  for i in range(6):d*=G[i][pi[i]]
  det=(det+d)%7
 assert det==5*pow(q,6,7)%7 and det in (3,5,6)
print('PASS: all fifteen budget profiles and all six nonzero norm scalings')
