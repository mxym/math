#!/usr/bin/env python3
from itertools import product
from math import comb
assert 7*(3*7-2*2)+2*7**2==217
assert 217+4*25-4*63==65
assert 65-22*5+99==54
assert (2-2*3-40,2+4*3+40)==(-44,54)
assert 7*(3*8-2*4)//4==28
for k in range(2,8):
    allowed={z for z in product(range(3),repeat=k) if all(z[i]+z[j] in (0,2) for i in range(k) for j in range(i))}
    expect={(0,)*k,(1,)*k}|{tuple(2*(i==j) for j in range(k)) for i in range(k)}
    assert allowed==expect
    assert 4*k+32+10*k+(67-14*k)==99
assert 67-14*4==11 and 67-14*5<0
assert sum((1,1,1))==3 and 2*(8+3)==22
print('PASS: charge, histogram, binary inverse norm, patterns and multiplicity bound.')
