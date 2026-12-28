from math import comb
from itertools import product
def J(m,n):
 q,r=divmod(m,n);return n*comb(q,2)+r*q
def pairs(dist,height):
 return [(x,y,l,r)for x,y,l,r in product(range(3),range(3),range(5),range(5))if 28-2*(x+y+l+r)==dist and (dist>=20 or max(x,y)<=1) and 4-l<=height and 4-r<=height]
for sq in (False,True):
 surviving={v for v in pairs(14,1) if 2*(6-v[0]-v[1])-2*sq<=8}
 if not sq:assert not surviving
 else:assert surviving=={(0,1,3,3),(1,0,3,3)}
for x in (0,1):
 y=1-x;mass=(6-2*x)-(6-2*y);outside=(9-(6-2*x),9-(6-2*y))
 assert 3*mass>outside[0] if mass>0 else -3*mass>outside[1]
assert J(12,9)+2*J(16,10)==15>2*comb(4,2)
assert J(9,9)+2*J(12,10)==4>3
s20=[(x,y,l,r)for x,y,l,r in pairs(20,4)if x==2]
assert all(max(4-l,4-r)>=3 and (max(4-l,4-r)==4 or min(4-l,4-r)==3)for x,y,l,r in s20)
s20=[v for v in s20 if not (max(4-v[2],4-v[3])==4 and min(4-v[2],4-v[3])>=3)]
assert s20==[(2,0,0,2),(2,0,1,1),(2,0,2,0)]
for path in (True,False):
 ub=0
 for e in range(4):
  for dp,dn in product(range(e+1),repeat=2):
   D=(12-4*e-dp-dn if path else 8-4*e+dp+dn)
   if D<0:continue
   ub=max(ub,17-5*e-(D+1)//2)
 assert ub==(11 if path else 13)
assert 36*comb(11,2)==1980 and 36*comb(13,2)==2808 and 3*2808//2==4212
print('PASS: fixed-axis, fixed-centres fiber <=min(36,24+floor(L20_ind/6)); genuine multiplicities per axis <=1980 path, 2808 square. No Fano within such a fiber; no exclusion of 016 asserted.')
