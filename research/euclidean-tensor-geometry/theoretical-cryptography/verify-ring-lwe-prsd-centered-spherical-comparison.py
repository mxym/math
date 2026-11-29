#!/usr/bin/env python3
"""Finite arithmetic and synthetic Gaussian checks for centered compensation."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, pi, sqrt


def chi_square_moments(k,degree):
    out=[F(1)]
    for j in range(degree):
        out.append(out[-1]*(k+2*j))
    return out


def exact_moments():
    for k in (1,2):
        # W=chi-square(k)/(2*pi*k), temporarily set pi=1.
        W=[x/(2*k)**i for i,x in enumerate(chi_square_moments(k,4))]
        assert W[1]==F(1,2)
        assert k*(W[2]-W[1]*W[1])==F(1,2)
        assert k*(W[2]-2*F(1,2)*W[1]+F(1,4))==F(1,2)
    count=0
    for a,c in product((F(1,21),F(3,7),F(1),F(5,3)),repeat=2):
        la=(a*c)**2
        assert (a*a+la/4+a*a*c) == (a*a+la/4+a*sqrt_rational(la))
        count+=1
    return count


def sqrt_rational(r):
    from math import isqrt
    p,q=isqrt(r.numerator),isqrt(r.denominator)
    assert p*p==r.numerator and q*q==r.denominator
    return F(p,q)


def integral_checks():
    count=0
    for w in (-.31,-.12,-.045,.03,.1,.2,.33):
        # Direct likelihood integration against the unit covariance density.
        bound=13.0
        K=1<<12
        step=2*bound/K
        seen=0.0
        for j in range(K):
            x=-bound+(j+.5)*step
            q_density=exp(-x*x/2)/sqrt(2*pi)
            likelihood=exp(x*x*w/(2*(1+w)))/sqrt(1+w)
            seen+=q_density*likelihood**2*step
        assert abs(seen-(1-w*w)**(-.5))<1e-12
        count+=1
    return count


def scale_checks():
    count=0
    for n,ell,kappa,t in product((2**10,2**20,2**40),(1,9,2**10),(.5,1.,3.),(.01,.7)):
        N=n*ell
        mean=t*t*((log(n)**2+1/(2*pi))/2)
        B=kappa*t*t*sqrt(N/log(N))
        xi2=B+mean
        F2=kappa*sqrt(N/log(N))+(log(n)**2+1/(2*pi))/2
        assert abs(xi2/(t*t*F2)-1)<1e-14
        profile=(.03,.1,1.,3.)
        for W in profile:
            R2=t*t*(log(n)**2+W)/2
            w=-(W-1/(2*pi))/(2*kappa*sqrt(N/log(N)))
            assert abs((xi2-R2)/B-(1+w))<1e-14
            count+=1
    return count


if __name__=="__main__":
    print("PASS exact real/complex normalizations and exponent checks:",exact_moments())
    print("PASS synthetic Gaussian likelihood integral checks:",integral_checks())
    print("PASS centered versus original width-scale checks:",scale_checks())
