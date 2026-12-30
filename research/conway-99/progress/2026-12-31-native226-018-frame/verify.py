"""Exact arithmetic for the native22 x genuine018 contact and two-owner refund."""
from itertools import product
from math import comb
from fractions import Fraction as F
def c2(k):return k*(k-1)//2
def balanced(n,s):
 q,r=divmod(s,n);return (n-r)*c2(q)+r*c2(q+1)
assert balanced(24,5*15)==81>80==8*c2(5)
assert balanced(24,4*15)==48==8*c2(4)
assert 4*15==12*2+12*3 and 12*c2(2)+12*c2(3)==48
assert 2*8-2==14>12
assert [(a,b) for a,b in product((-7,0,7),repeat=2)if a-b==14]==[(7,-7)]
assert [(s,t,c)for c in range(3)for t in range(3)for s in [6-2*t]if s+c>=8]==[(6,0,2)]
for c in (0,1,2):
 for n in range(3+(c==2)):
  assert 0<=n<=2+(c==2) and c2(n)<=1+2*(c==2)
for m in range(4):
 assert c2(m)<=m
 for j in range(7):assert 2*c2(m)-2*j*m>=-2*j*m
assert 9*(22-F(22**2,99))==154
assert [9*(j-F(22**2,99))for j in (1,8)]==[-35,28]
assert 154*154-35*35==22491 and 2*(35*35-28*28)==882
assert 35*35-F(154*154,44)==686
assert F(2*18*154,44)==126 and F(18*18,44)==F(81,11)
for n in range(1,100):
 q,r=divmod(22*n,99);lb=max(0,(99*q*q+r*(2*q+1)-22*n-n*(n-1)+13)//14)
 assert 22491*n+686*n*n-882*lb>0
print('PASS four and five contact packing; triple forces c=2, zero exterior intersections; 2-owner split inverse signs; native 028 refunds and 99 real-frame coefficients')
