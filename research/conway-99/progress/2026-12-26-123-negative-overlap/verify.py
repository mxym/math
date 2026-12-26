from math import comb
from itertools import product
for r in range(7):
 a=6-r
 assert r+38-12*a-2*comb(r,2)==-34+14*r-r*r
 # Independently check ordinary/high loss arithmetic for every possible cut through a positive station.
 for d in (2,3):
  for i in range(d+1):
   loss=int(d-i<2)
   assert i-loss==(int(i==2) if d==2 else int(i>=1)+int(i==3))
 for eQ,tA,eA,tB,eB in product(range(2),repeat=5):
  b=eQ+tA+eA;bb=eQ+tB+eB
  if max(b,bb)>1:continue
  da=tA+2*eA;db=tB+2*eB
  assert 2*b+2*bb-da-db-tA-tB+eQ==5*eQ
  lo=-34+14*r-r*r+5*eQ
  possible=[z for z in range(-12,10)if z%7==2 and z>=lo]
  if r>=5:assert not possible
  if r==4:assert possible==([]if eQ else [9])
  if r==3:assert possible==([9]if eQ else [2,9])
print("PASS: shared negative-set site deck, cross-sign reuse, and all native angle consequences.")
