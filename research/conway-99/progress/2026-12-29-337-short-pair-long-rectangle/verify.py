"""Exact finite checks for the proof, no external packages."""
from itertools import product
from fractions import Fraction as F
assert 2*16**2+21*16-14*32==400
assert 33+400//4+7*(-8)+6*16-242+99==30
assert 30+23-2*(14+4)==17
for e in product(range(2),repeat=4):
    a,b,c,d=e
    common=a*c+b*d
    assert 8+2*sum(e)-2*common<=12
for k in range(8,150):
    assert (2+F(64,12))*k*k>40*k+8*(k*k//4)
assert F(22,3)-2>0 and 40/(F(22,3)-2)<8
assert all(x*x>=8*abs(x)-15 for x in range(-7,8,2))
assert 98+8*56-15*12+38-12==392>280+8*12
assert 6*2*33*11==4356
print('PASS common-root short switch, all 16 contact masks, six-axis integer bound and global bank')
