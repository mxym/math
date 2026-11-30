#!/usr/bin/env python3
"""Exact small polynomial and factorial identities for forward trace-zero laws."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
from random import Random


def compositions(n,k,prefix=()):
    if n==1:
        yield prefix+(k,)
    else:
        for z in range(k+1):
            yield from compositions(n-1,k-z,prefix+(z,))


def polynomial_power(v,d):
    return {e:F(factorial(d),prod(factorial(a) for a in e))*prod(x**a for x,a in zip(v,e))
            for e in compositions(len(v),d)}


def gauss_prod(p,q):
    return sum(a*q.get(e,0)*prod(factorial(d) for d in e) for e,a in p.items())


def covariance():
    checks=0
    for r in range(2,6):
        for j in range(2,7):
            p=[polynomial_power(tuple(F(int(i==k))-F(1,r) for k in range(r)),j)
               for i in range(r)]
            for i,k in product(range(r),repeat=2):
                assert gauss_prod(p[i],p[k])==factorial(j)*(F(int(i==k))-F(1,r))**j
                checks+=1
            A=defaultdict(F)
            for pi in p:
                for e,a in pi.items():
                    A[e]+=a
            assert gauss_prod(A,A)/F(r*factorial(j))==(1-F(1,r))**j+(r-1)*(-F(1,r))**j
            # Formal directional derivative along the all-ones trace direction.
            d=defaultdict(F)
            for e,a in A.items():
                for i,t in enumerate(e):
                    if t:
                        d[e[:i]+(t-1,)+e[i+1:]]+=t*a
            assert not any(d.values())
    return checks


def shear():
    rng=Random(9)
    c=0
    for r in (2,4,8,16):
        for _ in range(20):
            xs=[F(rng.randrange(-7,8),rng.randrange(1,8)) for i in range(r)]
            a=sum(xs)/r
            sums=[sum(x**l for x in xs) for l in range(9)]
            for j in range(2,9):
                assert sum((x-a)**j for x in xs)==sum(
                    comb(j,l)*(-a)**(j-l)*sums[l] for l in range(j+1))
                # Coefficients of epsilon in sqrt(j!) U_j when T is fixed.
                T=F(3,7)
                S={1:T,**{l:F(l+3,5) for l in range(2,j+1)}}
                ell1=sum(comb(j,l)*(-T)*S[l] for l in range(1,j+1) if j-l==1)
                ell0=(-T)**j if j-1==1 else 0
                assert ell1+ell0==(-T*T if j==2 else -j*T*S[j-1])
                c+=1
    return c


def quadratic():
    checks=0
    for k in range(1,9):
        for m in range(9):
            raw=F(factorial(m)**2,(2*k)**m)*sum(
                prod(comb(2*a,a) for a in u) for u in compositions(k,m))
            mix=factorial(m)*prod(1+F(2*j,k) for j in range(m))
            assert raw==mix
            checks+=1
    return checks


if __name__=="__main__":
    print("PASS: residual Wick covariance entries:",covariance())
    print("PASS: exact binomial shear and first derivatives:",shear())
    print("PASS: quadratic mixture radial moments:",quadratic())
