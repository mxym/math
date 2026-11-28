#!/usr/bin/env python3
"""Exact finite algebra for the additive lattice Gaussian TV barrier."""
from fractions import Fraction as F
from itertools import product

count=0
for m in range(1,49):
    c2=0 if m%2 else 1
    for j in range(1,70):
        e=m*(2*j-1)
        lplus=(e+1+c2)//2
        lminus=(e+1-c2)//2
        assert lplus>=1 and lminus>=1
        assert 2*lplus-1-c2==e==2*lminus-1+c2
        count+=2
print('exact centered/half-centered Bernoulli factor matches:',count)

count=0
for r in (F(5,4),F(7,4),F(2),F(8,3),F(4),F(13,3),F(6),F(9)):
    for m in range(1,(r.numerator-1)//r.denominator+1):
        for T,j,k in product((F(1,3),F(10),F(37,5)),range(-3,4),range(-3,4)):
            c=F(0) if m%2 else F(1,2)
            U,V=m*T,(r-m)*T
            L=U*V/(U+V)
            e=(k-c)**2/U+(j-k+c)**2/V
            f=F(j*j)/(U+V)+(k-c-m*j/r)**2/L
            assert e==f
            count+=1
    nearest=int(r/2+F(1,2))
    assert 1<=nearest<r
    assert r/4-F(1,4)/r<=nearest*(r-nearest)/r<=r/4
print('completed squares and optimized integer lift:',count)

# Ratios use an arbitrary positive algebraic q in place of exp(-pi K);
# the exact series identity is rational in this variable and the phase.
def add(a,b): return a[0]+b[0],a[1]+b[1]
def scale(a,t): return t*a[0],t*a[1]
def expcos(t):
    return ((F(1),F(0)),(F(0),F(1,2)),(F(0),F(0)),(F(0),F(-1,2)),
            (F(-1),F(0)),(F(0),F(-1,2)),(F(0),F(0)),(F(0),F(1,2)))[t%8]
count=0
for r2,x in product(range(3,37),(F(1,3),F(1,2),F(2,3),F(3,4),F(4,5))):
    r=F(r2,2)
    block=(F(0),F(0))
    for l in range(8):
        block=add(block,scale(expcos(r2*(2*l+1)),(-1)**l*x**(2*l+1)))
    value=scale(block,1/(1-x**16))
    c2=expcos(2*r2)
    assert c2[1]==0
    expected=scale(expcos(r2),x*(1+x*x)/(1+2*x*x*c2[0]+x**4))
    assert value==expected
    assert (value==(0,0))==(r.denominator==1 and r.numerator%2==1)
    count+=1
print('geometric residue series and exact odd cancellation:',count)

count=0
for r,T,margin in product((F(11,10),F(5,4),F(2),F(7,3),F(4),F(6),F(11)),
                           (F(100),F(500,3),F(1000),F(10001,5)),
                           (F(1,20),F(1,3),F(3))):
    delta=r-1
    Y=int(T/2)/T
    K=delta/2+margin
    assert Y<=F(1,2)
    assert delta*Y*Y-2*K*Y+delta/4<0
    assert 2*K-delta*Y>0
    for l in range(int(T*Y)):
        y=(l+F(1,2))/T
        assert 0<y<Y
        assert delta*T*y*y-2*K*T*y<=-F(1,2)*delta*(l+F(1,2))
        count+=1
print('strict horizontal-contour and residue domination margins:',count)
