"""Exact finite incidence and real two-station bounds used in the proof."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
def norm(v):return sum(x*x for x in v)%7
def dot(v,w):return sum(x*y for x,y in zip(v,w))%7
def line(v):
 a=next(x for x in v if x);return tuple((x*pow(a,-1,7))%7 for x in v)
V=[v for v in product(range(7),repeat=5)if any(v)and norm(v)==0 and line(v)==v]
assert len(V)==400
G=set()
for i,x in enumerate(V):
 for y in V[i+1:]:
  if dot(x,y):continue
  h=frozenset([y]+[line(tuple((a*t+b)%7 for a,b in zip(y,x)))for t in range(7)])
  assert len(h)==8
  G.add(h)
assert len(G)==400
seen=Counter(v for h in G for v in h)
assert sorted(seen.values())==[8]*400
d=56*(F(4,9)-F(1,16))-21
assert d==F(7,18)
for e in (0,1):
 u=8*e-F(79,18)
 assert min(abs(u-j)for j in range(-21,22,2))==F(11,18)>d
print('PASS 400 points, 400 planes, every nonzero singular line on 8; opposite-support residual 11/18 > 7/18')