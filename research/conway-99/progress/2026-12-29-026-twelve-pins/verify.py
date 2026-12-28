from fractions import Fraction as F
from math import comb
assert __debug__
assert 26-F(12,2)<F(1008,50)
assert 26-F(13,2)-F(252,13)==F(3,26)
assert min(abs(F(v,2)-F(4-3*t,13))for v in range(-2,3)for t in range(13))==F(1,13)
assert F(87,169)>F(3,26)
for s in range(7,13):
 if s>=10:assert (s-11)**2-4<0
 if s==7:assert 12<4*s-8
 if s==8:assert 2*8+4<4*s-8
 if s==9:
  assert (s-11)**2-4==0
  for v in range(28):
   H0,H2=9-v,18-3*v
   if min(H0,H2)<0:continue
   H1=81-H0-H2-v
   assert H1+2*H2+3*v==90 and H2+3*v==18
   assert H0>5 or H2+v<12
assert 26*84912==2207712
print('PASS 65 rational midpoint distances, every s=7,...,12; 26T>=2207712 at the cited low-B endpoint')
