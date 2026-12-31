from fractions import Fraction as F
from math import ceil
from itertools import combinations
# Nine designated roots, retaining any further 3; likewise designate eight.
bounds={}
for r in (8,9):
 available=[]
 for t in range(12):
  n,a,b,c=43-r,-4-3*r,160-9*r,6*t-64-27*r
  den=n*b-a*a;assert den>0
  lower=F(b**3-2*a*b*c+n*c*c,den)
  min4=ceil((lower+4**4+r*3**4-1232)/8)
  if 4*min4<=264-3*t:available.append((t,min4))
 bounds[r]=available
assert not bounds[9] and bounds[8]==[(2,62),(3,57),(4,53),(5,49),(6,45),(7,41),(8,37),(9,33),(10,30),(11,26)]
# Reflected two spectra: compute cycle constants and triangle refunds using exact integer polynomials.
for t in range(12):
 for q in range((264-3*t)//4+1):
  z=[44,0,176,6*t,1232+8*q,90*t]
  import math
  f=lambda i: 6**i+11*3**i+(-1)**i*sum(math.comb(i,j)*(z[j]-4**j)for j in range(i+1))
  assert f(4)==3630+8*(33+q+3*t)
  assert f(5)==150*(11-t)+10*(396-4*q)
def project4(twist):
 def q(x):
  r=((x&1)*(x>>1&1))^((x>>2&1)*(x>>3&1))
  return r^((x&1)^(x>>1&1) if twist else 0)
 return q
p=project4(0);s=[x for x in range(1,16)if not p(x)];assert len(s)==9
lines={tuple(sorted((x,y,x^y)))for x,y in combinations(s,2)if x^y in s}
assert any(len(set(a+b+c))==9 for a,b,c in combinations(lines,3))
p=project4(1);s=[x for x in range(1,16)if p(x)];assert len(s)==10
lines={tuple(sorted((x,y,x^y)))for x,y in combinations(s,2)if x^y in s}
assert len(set(sum(x in a for a in lines)for x in s))==1 and sum(s[0] in a for a in lines)>0
for d,goal in ((8,144),(7,76)):
 n=1<<d;k=n//4;m=n//16
 plane=lambda k:max(9*k//4,2*k+d)
 assert max(9*n//16,plane(k),3*3*k//4,2*k+d,9*m,10*plane(m)//3)<=goal
print('PASS 444 exterior dimension at most 8; dimension 8 needs tZ>=2; C4 and C5 joint identities; long-024 binary inventories at most 144 (76 in dimension <=7).')
