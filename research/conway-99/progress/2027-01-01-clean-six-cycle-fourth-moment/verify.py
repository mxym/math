"""Exact second-to-fourth moment checks for the clean six-cycle bound."""
from fractions import Fraction as Q
from math import comb
if not __debug__:raise RuntimeError("run with assertions enabled")
def balanced(n,u):
    a,r=divmod(u,n)
    return n*comb(a,2)+r*a
slacks=[]
for e in range(28):
    u=108-4*e
    cap=306-e-90-balanced(18,2*e)-balanced(39,108+2*e)
    slack=cap-balanced(36,u)
    if e>14:
        assert slack<0
        continue
    x=108+8*e
    S=36*81-32*u+8*cap
    second=16+Q(7*x,9)-7*16
    third=64+Q(S-4*x,3)-7*64
    assert third+3*second==Q(S,3)+x-672
    if e<14:
        slacks.append(third+3*second)
        continue
    limit=cap
    assert (x,u,S,slack,second,third)==(220,52,1396,2,Q(676,9),-212)
assert len(slacks)==14 and max(slacks)==-Q(40,3)
# Joint histogram on L at e=14. u_i=0..4.
bad=[]
for n0 in range(3):
 for n3 in range(3):
  for n4 in range(3):
   n2=52-(36-n0-n3-n4)-3*n3-4*n4
   n1=36-n0-n2-n3-n4
   ns=[n0,n1,n2,n3,n4]
   if min(ns)<0 or sum(comb(i,2)*a for i,a in enumerate(ns))>limit:continue
   assert n4==0 and n0+n3<=2
   bad.append(2*n3*3*2*(4 if n0 else 2))
assert max(bad)==48
# Coefficient of the second degree moment after bounding d^T T d.
assert 3-Q(40,9)+Q(4*36,81)==Q(1,3)
upper=3*S-2*x-Q(4,9)*(10*S-25*x-48)+Q(4*36*S+2*x*x,81)-Q(4*36**2*x,729)+256
lower=7*256+third**2/second
assert upper==Q(192596,81) and upper<lower
print('PASS cubic obstruction for e=0..13, maximum', max(slacks))
print('PASS e=14: fourth moment upper',upper,'lower',lower,'gap',lower-upper)
