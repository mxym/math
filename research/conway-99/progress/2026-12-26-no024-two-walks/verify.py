from fractions import Fraction as F
from math import comb,floor
for s,expected in [(20,[0,1,3,5,6,7,6,6,4,4,0]),(22,[0,1,3,6,7,5,1])]:
 j=(s-2)//2;t=(s-18)//2
 raw_max=13*s//(j*j-3*s);res={}
 for m in range(1,raw_max+1):
  e=min(comb(m,2),floor(F((3*m*m+13*m)*s-j*j*m*m,2*(3-t)*s)))
  for k in range(-m,m+1):
   if k*s==j*m:continue
   c=s*k*k+16*m-2*k*j*m+6*comb(m,2)
   e=min(e,(c-14)//(2*(3-t)))
  if e>=0:res[m]=e
 assert res==dict(enumerate(expected,1));print('PASS',s,'individual degree ceilings',res)
for s,m in [(20,6),(22,5)]:
 j=(s-2)//2;t=(s-18)//2;k=3 if s==20 else 2
 assert k*k*s+16*m-2*k*j*m+6*comb(m,2)-2*(3-t)*7==14
# The m=5,e=6 case at 022: 16 minus 4 per distance-two nonedge.
assert 4*22+16*5-4*10*5+6*comb(5,2)-2*6==16
for k in range(6):assert (35+(5-2*k)**2)//2==[30,22,18,18,22,30][k]
print('PASS cluster endpoints, half-sum packet norms')
