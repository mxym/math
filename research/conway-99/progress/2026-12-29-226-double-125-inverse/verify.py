from itertools import product,combinations
from math import comb
from collections import Counter
V=set(range(10));X={0,2,4,6};U=V-X;cnt=Counter()
for ch in combinations(range(10),4):
 Y=set(ch)
 if any((v^1) in Y for v in Y):continue
 VY=V-Y;r=len(X&Y)
 for a,A,b,B in product(U,VY,U,VY):
  ep=len({a,A}&U&VY);eq=len({b,B}&U&VY)
  cp=len((U-{a})&(VY-{A}));cq=len((U-{b})&(VY-{B}))
  s=24-(2+r+3+cp+cq)
  assert s==15-3*r+ep+eq
  cnt[s]+=1
  if s!=14:continue
  assert r==1 and ep+eq==2 and len(U&VY)==3
  w,=X&Y;assert (w^1) in U&VY
  z0=V-(U-{a})-(VY-{A});z1=V-(U-{b})-(VY-{B})
  assert w in z0&z1 and len(z0)+len(z1)==4
  if comb(len(z0),2)+comb(len(z1),2)<=2:assert len(z0)==len(z1)==2
for e in range(3):assert 7*6+2*e-2*18==2*(e+3)
for x in range(15):assert min(x,14-x)<11
for w,z in product(range(41),repeat=2):
 if 2!=w+z:continue
 for p in range(5):
  if comb(p,2)+comb(4-p,2)<=z:assert (w,z,p)==(0,2,2)
print('PASS',sum(cnt.values()),'ordered hole markings;',cnt[14],'at distance fourteen; 2K2 inverse, isolated negative edge and exact incidence')
