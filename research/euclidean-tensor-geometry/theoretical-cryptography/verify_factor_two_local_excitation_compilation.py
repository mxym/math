#!/usr/bin/env python3
"""Exact local identities for FactorTwoLocalExcitationThreshold.md."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


ZERO=F(0),F(0)
ONE=F(1),F(0)


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def conjugate(x):
    return x[0],-x[1]


v=F(1,2),F(1,2)
w=F(1,2),F(-1,2)


def applyV(state,inverse=False):
    p,q=(conjugate(v),conjugate(w)) if inverse else (v,w)
    a,b=state
    return add(mul(p,a),mul(q,b)),add(mul(q,a),mul(p,b))


def toffoli_checks():
    cnt=0
    for a,b,c in product((0,1),repeat=3):
        z=(ONE,ZERO) if c==0 else (ZERO,ONE)
        if b:
            z=applyV(z)
        after=b^a
        if after:
            z=applyV(z,True)
        after^=a
        if a:
            z=applyV(z)
        assert after==b
        assert z==((ZERO,ONE) if c^a*b else (ONE,ZERO))
        cnt+=1
    return cnt


def weak_checks():
    k=0
    for o,j in product((0,1),repeat=2):
        # Verify the exact generator coefficient from each CZ conjugation.
        terms=[(-1)**(u+u*o+v*j) for u,v in product((0,1),repeat=2)]
        assert F(sum(terms),4)==o*(1-j)
        assert sum(abs(a) for a in terms)==4
        k+=1
    for a,b in product(range(-21,22),range(1,23)):
        t=F(a,b)
        p=(1-t*t)/(1+t*t)
        q=2*t/(1+t*t)
        z=p,q
        assert mul(z,conjugate(z))==ONE
        k+=1
    return k


def slack():
    seen=0
    for q,m,g in product((16,49,144,300), (0,1,5,16,100),
                           (F(1,12),F(1,100),F(1,10**8))):
        if m>q:
            continue
        N=2*q+m
        k=min(F(1,q*q),g/(1000*N))
        # Conservative previous mean and both remaining reserves.
        r=F(2,3)+g/2+g/500
        assert r+N*k<F(2,3)+g
        assert F(1,q)+2*F(1,q*q)+k <= F(2,q) <= F(6,N)
        yes=(F(2,3)+g/3)*(1-g/32)-g/100-k
        no=g/32+g/100+k
        assert yes>F(2,3) and no<F(1,3)
        seen+=1
    return seen


if __name__ == "__main__":
    print("EXACT Toffoli basis controls",toffoli_checks())
    print("EXACT phase and rotation arithmetic",weak_checks())
    print("EXACT compiled resource corners",slack())
    print("PASS")
