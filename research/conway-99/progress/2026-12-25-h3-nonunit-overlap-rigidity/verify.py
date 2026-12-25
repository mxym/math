from itertools import product
from math import comb
# original b at a high / satellite; literal root count at the H3 high
assert [(h,b) for h in range(5) for b in (-1,0,1) if h-2-b==2]==[(3,-1),(4,0)]
assert [(h,b) for h in range(5) for b in (-1,0,1) if h-2-b==1]==[(2,-1),(3,0),(4,1)]
for p in (1,2):
 assert 2+p-3==p-1
assert 4*comb(6,2)==60 and 4*6==24
# Weighted -4 margin; binding rows are not sampling, verify all degree parameters.
for a in (1,2):
 for i in (0,1): # K or Z
  for m,n,j,Y in product(range(a+1),range(a+1),range(5-a),range(2) if i else [0]):
   k=(m+j-n)+(3-2*Y if i else 0); z=(1 if i else 2)-m-n
   if min(k,z)<0:continue
   wt=(7 if i else 5)+j
   upper=5*k+7*z+2*(4-a)-j
   assert 4*wt-upper==2*a-2+2*m+12*n+10*i*Y
# Equality obstruction using the physical 24 ordinary negatives, 14 link size and |J|=3.
for l0,l1,l2 in product(range(15),range(15),range(4)):
 l=l0+l1+l2
 if not 8<=l<=14:continue
 for k0,k1,k2 in product(range(25),range(25),range(4-l2)):
  k=k0+k1+k2
  if k>24 or 2*k!=3*l+l1+2*l2:continue
  assert 2*k+4*k0+6*l0!=6*k2+8*l2
print('PASS H3 linked receiver classes, 60/24 physical choice caps, both weighted row identities and strict three-root one-sided kernel obstruction.')
