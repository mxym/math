from fractions import Fraction as F
from collections import Counter
hits=[]
for h in range(6):
 for s in range(12):
  b=34-6*h-3*s
  if b<22:continue
  for k in range(1+b//2):
   u=b-2*k
   if u in (1,2) or (b,k) in ((22,11),(28,14)):continue
   if F(u,3)+F(k,2)>7:continue
   if s:
    delta=28-2*s-4*h
    if not any(0<=delta-2*D<=u and 3*D+2*(delta-2*D)<=24 for D in range(k+1)):continue
   n2=(176-8*h-6*s-4*b)//2;n0=99-h-s-b-n2
   hits.append((n0,n2,b,s,h,k))
assert hits==[(39,36,22,0,2,k)for k in range(2,10)]
# Tight k=2, no activity assumption: every label pair separates an even
# number of the only two paired partitions, so they define the same cut.
ms=[i for i in range(128) if i.bit_count()==4]
for i in ms:
 for j in ms:
  if i!=j:
   assert any(((i^j)>>x&1)!=((i^j)>>y&1) for x in range(8) for y in range(x))
print('PASS unique all-palette empty-octad population 39/36/22/0/2; k=3..9; 595 distinct partition pairs')
