
from fractions import Fraction as F
Wself = F(7,3)*(F(204,3969)-F(144,3969*42))
Wpair = F(7,3)*(F(-39,3969)-F(144,3969*42))
assert (Wself,Wpair)==(F(52,441),-F(11,441))
px=F(4,9)-Wself-F(4,49)
xy=F(1,63)-Wpair-F(4,49)
assert (px,xy)==(F(12,49),-F(2,49))
for m in range(1,8):
 assert 2*(F(2*m,7)**2)/(px+xy)==F(4*m*m,5)
 assert m*(14-2*m)>=F(4*m*m,5) if m<=5 else m*(14-2*m)<F(4*m*m,5)
for a in (0,1):
 for e in (0,1,2):
  for v in (0,1):
   for k in range(4):
    r=F(2-9*v,63)-2*Wpair-F(k,21)-2*F(3*a+e-2,49)
    assert r==F(8-6*a-2*e,49)-F(v,7)-F(k,21)
    assert F(5*(4-3*a-e),7)+7*r==4-3*a-e-v-F(k,3)
assert 6*9*2==108
print('PASS: exact two-anchor projection and fivefold occupancy obstruction')

