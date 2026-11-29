#!/usr/bin/env python3
"""Exact formal identities and finite sign weights for common Gaussian compensation."""
from fractions import Fraction as F
from itertools import product
from math import factorial, prod

DEG = 8
U = (F(0), F(1))+(F(0),)*(DEG-1)
ONE = (F(1),)+(F(0),)*DEG
ZERO = tuple(F(0) for _ in ONE)


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(a,c):
    return tuple(F(c)*x for x in a)


def times(a,b):
    return tuple(sum(a[j]*b[k-j] for j in range(k+1)) for k in range(DEG+1))


def log_unit(a):
    assert a[0]==1
    u=plus(a,scale(ONE,-1))
    z,p=ZERO,ONE
    for k in range(1,DEG+1):
        p=times(p,u)
        z=plus(z,scale(p,F((-1)**(k-1),k)))
    return z


def inv_unit(a):
    assert a[0]==1
    u=plus(ONE,scale(a,-1))
    z,p=ONE,ONE
    for _ in range(DEG):
        p=times(p,u)
        z=plus(z,p)
    return z


def check_formal_gaussian():
    n=0
    for r,tau,s in product((1,2,3,10,35),(F(-1),F(1)),(F(1,3),F(1),F(8,3),F(-2))):
        upper=plus(ONE,U)
        lower=plus(ONE,scale(U,-1))
        wt=scale(U,tau)
        planted=plus(ONE,wt)
        # SD expression from the ratio of the two densities, not from (6).
        c0=scale(plus(log_unit(lower),scale(log_unit(upper),-1)),F(r,4))
        cX=scale(times(planted,plus(inv_unit(lower),scale(inv_unit(upper),-1))),F(1,4))
        mean=plus(c0,scale(cX,r))
        assert mean[:3]==(0,0,F(r,2)*tau)
        cX_expected=scale(times(U,inv_unit(plus(ONE,scale(wt,-1)))),F(1,2))
        assert cX == cX_expected
        def centered_cgf(c):
            logarg=plus(ONE,scale(c,-2*s))
            return scale(plus(scale(c,-2*s),scale(log_unit(logarg),-1)),F(r,2))
        h_cgf=centered_cgf(scale(cX,tau))
        assert h_cgf[:3]==(0,0,F(r,4)*s*s)
        assert scale(times(cX,cX),2*r)[:3]==(0,0,F(r,2))
        midpoint_mean=scale(plus(wt,scale(log_unit(planted),-1)),F(r,2))
        midpoint_cgf=centered_cgf(scale(wt,F(1,2)))
        assert midpoint_mean[:3]==(0,0,F(r,4))
        assert midpoint_cgf[:3]==(0,0,F(r,4)*s*s)
        n += 1
    return n


def check_sign_weights():
    n,c=0,0
    magnitudes=(F(-1,4),F(0),F(1,7),F(1,3))
    for m in range(1,6):
        signs=list(product((-1,1),repeat=m))
        for h in product(magnitudes,repeat=m):
            V=sum(w*w for w in h)
            if not V:
                continue
            scores=[sum(t*w for t,w in zip(e,h)) for e in signs]
            exact=tuple(F(sum(x**j for x in scores),len(signs)*factorial(j))
                        for j in range(DEG+1))
            cosh_product=ONE
            for w in h:
                cosh_product=times(cosh_product,tuple(w**j/F(factorial(j)) if j%2==0
                                                       else F(0) for j in range(DEG+1)))
            assert exact==cosh_product
            assert all(exact[2*j] <= (V/2)**j/F(factorial(j)) for j in range(DEG//2+1))
            for cutoff in {x for x in scores if x>0}:
                p=F(sum(x>=cutoff for x in scores),len(signs))
                rate=cutoff**2/(2*V)
                # The exact probability is below a rational relaxation of the exponential bound.
                assert p*sum(rate**j/F(factorial(j)) for j in range(9)) <= 1
                c += 1
            n+=1
    return n,c


def check_exponents():
    checks=0
    for x,y in product((F(1,3),F(1),F(2),F(7,3)),repeat=2):
        a,lam=x*x,y*y
        L=lam/2+x*y
        assert L**2/lam == a+lam/4+x*y
        # Original relative covariance box [1-delta,1], delta=2u/(1+u).
        # Its variance-count coordinate is four times the midpoint one to leading order.
        assert (4*lam)/16==lam/4 and x*(2*y)/2==x*y
        for eps in (F(1,13),F(3,7)):
            slope=2*(x*y+eps)/lam
            score=slope*(x*y+eps)-slope*slope*lam/4
            assert score==(x*y+eps)**2/lam>a
            checks+=1
    return checks


if __name__=="__main__":
    print("PASS formal Gaussian covariance and centered log-moment rows:",check_formal_gaussian())
    print("PASS sign weights and exact rational tail comparisons:",*check_sign_weights())
    print("PASS midpoint / endpoint exponent rows:",check_exponents())
