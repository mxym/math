#!/usr/bin/env python3
"""Generated finite CRT collision checks plus scalar Gaussian sanity checks."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import comb, exp, log, pi, sqrt, ceil
from random import Random

rng=Random(120327)


def lines(q,ell):
    for pivot in range(ell):
        yield from ((0,)*pivot+(1,)+tail for tail in product(range(q),repeat=ell-pivot-1))


def qol(x,v,q):
    pivot=next(i for i in range(len(v)) if v[i])
    return tuple((x[i]-x[pivot]*v[i])%q for i in range(len(v)) if i!=pivot)


def collexp(q,ell,g):
    words=list(product(list(product(range(q),repeat=ell)),repeat=g))
    designs=list(product(list(lines(q,ell)),repeat=g))
    combs=0
    for trial in range(8):
        weights=[rng.randrange(0,9) for _ in words]
        scale=1+max(sum(weights),1)
        c=F(q**(ell-1)*(q-1),q**ell-1)
        W=F(q**(ell-1),c)-1
        mu=F(sum(weights),scale)
        direct=0
        for v in designs:
            d=defaultdict(int)
            for x,w in zip(words,weights):
                ix=tuple(qol(x[j],v[j],q) for j in range(g))
                d[ix]+=w
            direct+=sum(k*k for k in d.values())
            combs+=1
        direct=F(direct*q**((ell-1)*g),len(designs)*scale**2)
        rhs=F(0)
        for a in range(1<<g):
            P=defaultdict(int)
            S=[j for j in range(g) if a>>j&1]
            for x,w in zip(words,weights):
                P[tuple(x[j] for j in S)]+=w
            rhs+=c**g*W**len(S)*F(sum(w*w for w in P.values()),scale**2)
        assert direct==rhs and rhs>=mu**2
        assert c**g*(1+W*F(1,q**ell))**g==1
        if g>0:
            # Replacing the conditional line factor by its unconditioned
            # nonzero-vector counterpart fails the uniform baseline.
            assert (1+F(q**(ell-1)-1,q**ell))**g>1
    return combs


print('PASS exact conditioned CRT line collisions:',
      sum(collexp(q,ell,g) for q,ell,g in ((2,2,3),(2,3,2),(3,2,3),(3,3,2),(5,2,2))))


cuts=0
for g in range(1,121):
    assert sum(F(1,2*(s+1)**2) for s in range(g+1))<1
    for ell in (2,3,4,7):
        Q=2*g+1
        for s in range(1,g+1):
            exp_delta=F(100*Q**((ell-1)*s),2*(s+1)**2*comb(g,s))
            assert exp_delta>3 # fixed C*=log 100 is sufficient in these cases
            cuts+=1
print('PASS exact cutoff budgets and positive loss slack:',cuts)


def shifted(q,r,x,u,a):
    """Two integer Gaussians on a synthetic index-q linear congruence."""
    M=ceil(sqrt(42/a))+2
    weights=[exp(-a*(i+u[0])**2) for i in range(-M,M+1)]
    w2=[0.0]*q
    for i in range(-M,M+1):
        w2[i%q]+=exp(-a*(i+u[1])**2)
    total=sum(w*w2[(x-r*i)%q] for i,w in zip(range(-M,M+1),weights))
    return total


gauss=0
for q,r in ((5,2),(13,5),(17,4),(29,12)):
    assert (r*r+1)%q==0
    for a in (.009,.014,.018):
        for repeat in range(6):
            u=(rng.random(),rng.random())
            x=rng.randrange(q)
            M=shifted(q,r,x,u,a)
            assert abs(M/(pi/a/q)-1)<2e-5
            for z in (-.2,-.07,.09,.24):
                tilted=shifted(q,r,x,u,a*(1-z))/M
                assert abs(tilted*(1-z)-1)<2e-5
                gauss+=1


def dens(t,x):
    x=(x+.5)%1-.5
    return sqrt(pi/t)*sum(exp(-pi*pi*(x+k)**2/t) for k in range(-12,13))

aff=0
for t in (.05,.12,.3,.6,1.15,2.5):
    for shift in (.05,.19,.327,.5):
        val=sum(sqrt(dens(t,(i+.5)/2000)*dens(t,(i+.5)/2000+shift))
                for i in range(2000))/2000
        upper=sum(exp(-pi*pi*(shift+k)**2/(4*t)) for k in range(-20,21))
        assert val<=upper+2e-12
        aff+=1
print('PASS shifted-coset energy tilts and unfolded affinities:',gauss,aff)

# Direct quadrature of the clipped lognormal at synthetic limiting parameters.
from math import erf
phi=lambda x: (1+erf(x/sqrt(2)))/2
tests=0
for l in (.02,.1,.5,1.,2.,6.):
    for c0 in (.08,.31,.7,1.):
        a=(l-log(c0))/sqrt(2*l)
        formula=phi(a)-c0*phi(a-sqrt(2*l))
        K=30000
        dx=18/K
        numeric=sum(max(0,1-c0*exp(sqrt(2*l)*x-l))*exp(-x*x/2)/sqrt(2*pi)
                    for x in (-9+(i+.5)*dx for i in range(K)))*dx
        assert abs(numeric-formula)<3e-7
        tests+=1
print('PASS clipped lognormal integral:',tests)
