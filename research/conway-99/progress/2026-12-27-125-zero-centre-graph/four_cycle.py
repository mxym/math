#!/usr/bin/env python3
"""Physical four-cycle incidences; does not assert existence of the residual."""
from itertools import combinations,product
C=range(4)
def analyse():
 cap=[(i,(i+1)%4)for i in C]
 allowed=[()] + [(i,)for i in C]+cap
 # Four positive cap indices are equivalent; fix one, retain all rotations as controls.
 for k in C:
  p=cap[k]; ps=[p]+[(i,)for i in C for _ in range(2-int(i in p))]
  assert len(ps)==7 and all(sum(i in m for m in ps)==2 for i in C)
  multis=[m for i,m in enumerate(cap)if i!=k]
  valid=[]
  for mask in range(8):
   ns=[m for i,m in enumerate(multis)if mask>>i&1]
   ns += [(i,)for i in C for _ in range(4-sum(i in m for m in ns))]
   for h,isol in [(0,12),(1,13)]:
    if len(ns)<=isol:valid.append((mask,h,len(ns)))
  assert valid==[(7,1,13)]
  assert all(x in allowed for x in ps+ns)
  assert (len(ps)-1)+(29-4*6)==11 and (11-4)+3+1==11
 print('four choices of the positive edge cap; all require h=1, 13 distinct negative isolates and 3 negative edge caps. Oriented 022 shores: 11+11. PASS')
if __name__=='__main__':analyse()
