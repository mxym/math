"""Literal 016 cross-deck and opposite-pencil occupancy arithmetic."""
from itertools import product
from collections import Counter
from math import comb
from pathlib import Path
from runpy import run_path
R=[53,77,83,106,154,166,169,212]
N=[v<<8 for v in R]+[sum((v>>j&1)<<i for i,v in enumerate(R))for j in range(8)]
edges=Counter()
for p,q in product(range(8),range(8,16)):
 if N[p]>>q&1:continue
 left=[a for a in range(8,16) if N[p]>>a&1]
 right=[a for a in range(8) if N[q]>>a&1]
 assert len(left)==len(right)==4
 edges[sum(N[i]>>j&1 for i in left for j in right)]+=1
assert edges=={6:16,7:16}
M=run_path(str(Path(__file__).with_name('family.py')))
r5=M['family'](5); assert len(r5)==8
assert not [(s,t,u) for s,t,u in product(range(11),repeat=3) if s+t+u<=10 and s+2*t+3*u==24 and t+3*u<=15]
for m in range(6):
 for a,b,c in product(range(13),repeat=3):
  if a+b+c>12 or a+2*b+3*c!=4*m or b+3*c>comb(m,2):continue
  d=b+3*c
  assert d>=4*(m-3)
  if m==3 and d==0:continue
  assert d>=m-2 and d>=3*m-8
print('PASS 32 native nonedges:',sorted(edges.items()),'; six mothers impossible; five-mother incidence orbits:',len(r5))
