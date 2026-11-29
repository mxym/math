#!/usr/bin/env python3
"""Synthetic regression identities for shared reuse; not an RLWE solver."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, factorial, log1p

exact=0
for n in (2,3,4):
    for M in (1,2):
        for a in (F(1,2),F(2,3),F(3,4)):
            for idx in range(n):
                xs=list(product(range(-M,M+1),repeat=n))
                u=lambda x:x[idx]**2
                w0=[a**(6*sum(y*y for y in x)) for x in xs]
                for h,k in ((F(1),6),(F(3,2),4),(F(2),3),(F(3),2)):
                    w1=[a**(6*sum(y*y for y in x)-(6-k)*u(x)) for x in xs]
                    wtilt=[a**(-(6-k)*u(x)) for x in xs]
                    assert [p*q for p,q in zip(w0,wtilt)] == w1
                    z0,z1=sum(w0),sum(w1)
                    for j in range(3):
                        scores=[F((sum(x)%5+j)%7,6) for x in xs]
                        target=sum(b*s/z1 for b,s in zip(w1,scores))
                        alt=sum(b*w*s/z1 for b,w,s in zip(w0,wtilt,scores))
                        assert target==alt
                        exact+=1

cont=0
for alpha in range(1,8):
    for a in range(1,9):
        h=1+F(a,10)
        c=2-2/h
        m=(1-c)**(-alpha) * h**(-2*alpha)
        assert m==(h*(2-h))**(-alpha)
        cont+=1

tails=critical=0
def grep(a,x):
    return exp(-x)*sum(x**j/factorial(j) for j in range(a))
for a in range(1,8):
    for eps in (1e-5,1e-9,1e-14,1e-22):
        for h in (1.5,2.,3.,5.):
            l=log(exp(1)/eps)
            R=h*(l+(a-1)*log(l)+10)
            assert grep(a,R/h)<eps/4
            # Gamma scaled tail and the exact rare-set relation at the same R.
            q,p=grep(a,R),grep(a,R/h)
            if h>2:
                normalized=q/p**h*(R/h)**((h-1)*(a-1))
                assert 0.01<normalized<1e18
            tails+=1
        # Direct critical variance and legal small perturbation.
        R=2*log(1/eps)
        V=2**(-2*a)*R**a/factorial(a)
        u=4*eps*2**(-a)*exp(R/2)/V
        if eps<=1e-9:
            assert u<.25
        critical+=1

print("PASS exact finite tilted expectation, moment identity, continuous tails, critical perturbations:",
      exact,cont,tails,critical)
