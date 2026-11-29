#!/usr/bin/env python3
"""Finite exact checks for a stipulated wrapped heat reconstruction."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def taylor():
    J=44
    a=[F((-1)**j,factorial(2*j+1)) for j in range(J+1)] # sinc with variable pi*z
    b=[sum(a[r]*a[j-r] for r in range(j+1)) for j in range(J+1)]
    v=[F(1)]
    for j in range(1,J+1):
        v.append(-sum(b[r]*v[j-r] for r in range(1,j+1)))
    assert v[:5]==[F(1),F(1,3),F(1,15),F(2,189),F(1,675)]
    for j in range(J+1):
        assert sum(b[r]*v[j-r] for r in range(j+1))==int(j==0)
        # Cauchy upper interval: |a_j| <= 3*(1/2)^(-2j).
        assert abs(v[j]) * F(22,7)**(2*j) <= 3*4**j
    return J+1


def aliases():
    cnt=0
    for m,k,n in product(range(2,23),range(-11,12),range(-11,12)):
        # Sum phases after removing the half-bin term. A complete cycle
        # of a nontrivial root of unity gives zero.
        d=n-k
        powers=tuple((d*j)%m for j in range(m))
        if d%m:
            u=set(powers)
            assert len(u)>1 and all(powers.count(i)*len(u)==m for i in u)
        else:
            # Half-bin multiplier exp(i*pi*d/m) = (-1)**(d/m).
            assert set(powers)=={0}
            assert F(d,2*m)%1 in (F(0),F(1,2))
            assert (-1)**((d//m)%2) == (1 if F(d,2*m)%1==0 else -1)
        cnt+=1
    for m in (16,63,128,1024):
        for k in range(-(m//4),m//4+1):
            for l in tuple(range(-8,0))+tuple(range(1,9)):
                assert abs(k+l*m) >= (abs(l)-F(1,4))*m
                cnt+=1
    return cnt


def guards():
    # Use pi<22/7 for the small correction, pi^2>9 for the far exponent.
    v=2*(F(1,256)+F(22,7*64))
    assert v<F(1,9) and 3*v*v/(1-v*v)<F(3,80)
    cnt=0
    for j,m in product(range(9,121), (1024,1025,2048,9000)):
        d=F(j,8)
        assert d>1
        assert F(9,64)*(F(3,4)*d*d-F(1,4))>=F(1,1024)*(d*d-1)
        assert F(9*m,256)>=36
        cnt+=1
    # High-frequency polynomial exponent is absorbed by half the prescribed heat.
    assert 64-F(4,1024)>=32
    return cnt


if __name__=="__main__":
    print("PASS reciprocal Taylor terms / alias signs / positivity exponents:",
          taylor(), aliases(), guards())
