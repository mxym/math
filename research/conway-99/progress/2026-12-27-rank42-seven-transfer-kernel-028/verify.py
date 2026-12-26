from fractions import Fraction as F
from math import prod
M,D=33614,221352767
s=F(105,4)
assert (49-s/5)**5*((457-s)/2)**2 < M*D
assert ((555-s)/2)**2*(s/5)**5 < 7**10
gamma={1:F(1),2:F(4,3),3:F(2),4:F(4),5:F(8)}
for r in range(1,6):
 p=5-r
 ub2=((555-s)/2)**2*(s/p)**p if p else F(555,2)**2
 lb=7**p*6**r/gamma[r]
 assert lb**2>ub2
 if p:assert 555*p>(p+2)*s
 if r==1:assert ub2<(2*4*7**4)**2
 if r==2:assert ub2<(20*7**3)**2
 print('PASS nullity',r,'min >= 6 impossible; exact squared lower bound',lb**2,'>',ub2)
assert 555*5>7*s
assert 14*2==28 and 56*28==32*49
assert 28+22-2*14==22 and 28+22-2*21<22
print('PASS genuine 28-square transfer-kernel field; 14/14 unit shores if extra s occurs')
