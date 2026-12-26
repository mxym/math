#!/usr/bin/env python3
"""Integer endpoint checks for the unit-123 square inverse; no enumerated graph needed."""
from collections import Counter
from itertools import combinations,product
assert [a for a in range(8) if 4*a>=3*(7-a) and 4*(7-a)>=3*a]==[3,4]
# Fano-product calculation for two putative nonunit +7 tickets.
assert 2-9+2*7==7 and 4-9==-5
# Number of 121s at a square saturated by five 016s and five product-two pairs.
ts=sorted({tuple(sorted(x,reverse=True)) for x in product((0,1,2,3,4,5,7),repeat=5)if sum(x)==28})
assert ts==[(7,7,5,5,4),(7,7,7,4,3),(7,7,7,5,2),(7,7,7,7,0)]
def occup(e,dn):
 dp=2*e;s=48-4*e;C=(20-6*e-dn-dp)//2
 out=[]
 for ct in product(range(1+C),repeat=3):
  n2,n3,n4=ct
  if n2+3*n3+6*n4!=C:continue
  n1=s-2*n2-3*n3-4*n4
  if n1<0 or n1+n2+n3+n4>76:continue
  out.append((n1,n2,n3,n4))
 return out
for e,cases in [(0,[2]),(1,[4,6])]:
 rows=[r for dn in cases for r in occup(e,dn)]
 A=max(2*n1+2*n2+3*n3+3*n4 for n1,n2,n3,n4 in rows)
 noF=max(2*n1+n2+n3+n4 for n1,n2,n3,n4 in rows)
 assert A==(88 if e==0 else 85) and noF==(84 if e==0 else 83)
 print('positive edges',e,'maximum receipts',A,'without 014',noF)
print('PASS: at least one unit 123 per five-angle-two saturated-square receipt; unit inverse <= 88 or 85')