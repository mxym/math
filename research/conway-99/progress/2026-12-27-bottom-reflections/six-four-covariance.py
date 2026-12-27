#!/usr/bin/env python3
from itertools import product
from math import comb
b=lambda n:n*(n-1)//2
assert all(b(r-a-c)==b(r)+a+c+a*c-r*(a+c) and b(r-a-c)>=0
           for r,a,c in product(range(7),range(2),range(2)))
assert all(2*a+2*c-a*c==4-(a==c==1) for a,c in product((1,2),repeat=2))
rows=[ds for ds in product(range(7),repeat=4) if sum(ds)==12]
assert min(sum(b(z) for z in ds) for ds in rows)==12
assert [ds for ds in rows if sum(b(z) for z in ds)==12]==[(3,)*4]
# Enumerate honest integer distance consequences, not host realizability.
opts=[(e,30-2*m) for m,e in product(range(13),range(4)) if 4*m>=12+7*e and 30-2*m>=14
      and 30-2*m not in (14,16,18)]
assert set(opts)=={(0,20),(0,22),(0,24),(1,20)}
prs=list(product((1,2),repeat=2))
ds=set()
for t in product(prs,repeat=5):
 if sum(x for x,y in t)==sum(y for x,y in t)==7 and t.count((1,1))<=1:
  ds.add(tuple(t.count(s) for s in prs))
assert ds=={(1,2,2,0)}
print("PASS 7x2x2 exact covariance, 4 noncrossing distance bins, rigid (1,20) K inventory",ds)
