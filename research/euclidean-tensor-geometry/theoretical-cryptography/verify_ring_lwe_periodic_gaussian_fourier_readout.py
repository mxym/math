#!/usr/bin/env python3
"""Finite algebraic and 1D Fourier checks for prescribed Gaussian states."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, ceil, pi
from cmath import exp as cexp


def quadratic(v,G):
    return sum(a*b*G[i][j] for i,a in enumerate(v) for j,b in enumerate(v))


def exact_midpoints():
    checks=0
    for G in (((1,),), ((2,1),(1,2)), ((3,-1),(-1,2))):
        n=len(G)
        mmax=4 if n==1 else 2
        pts=tuple(product(range(-mmax,mmax+1),repeat=n))
        a=F(1,3)
        for q in range(2,7):
            for p in ((0,)*n,tuple(i+1 for i in range(n))):
                before=defaultdict(F)
                after=defaultdict(F)
                groups=defaultdict(list)
                for x in pts:
                    groups[tuple(i%q for i in x)].append(x)
                for k,fs in groups.items():
                    for x,y in product(fs,repeat=2):
                        sign=(-1)**(sum(b*(j-h) for b,j,h in zip(p,x,y))%2)
                        before[k]+=sign*a**(quadratic(x,G)+quadratic(y,G))
                zmax=2*mmax//q
                for z in product(range(-zmax,zmax+1),repeat=n):
                    for j in pts:
                        med=tuple(x+F(q*w,2) for x,w in zip(j,z))
                        x=tuple(i+F(q*v,2) for i,v in zip(med,z))
                        if not all(-mmax<=t<=mmax for t in x):
                            continue
                        k=tuple(int(t)%q for t in x)
                        e=2*quadratic(med,G)+F(q*q,2)*quadratic(z,G)
                        assert e.denominator==1 and e==quadratic(x,G)+quadratic(j,G)
                        sign=(-1)**(q*sum(a*v for a,v in zip(p,z))%2)
                        after[k]+=sign*a**int(e)
                        checks+=1
                assert before==after
    return checks


def normalize(w):
    s=sum(w)
    assert s>0
    return [r/s for r in w]


def one_dimensional():
    checks=0
    for q in range(2,13):
        for ratio in (F(1,6),F(1,3),F(1,2),F(1),F(2)):
            r=q*float(ratio)
            for center in (F(0),F(1,2*q),F(1,7),F(-3,5),F(9,8)):
                # Regime B path: unfold input amplitudes, stabilize by subtracting nearest exponent.
                z=float(center)*q
                j0=round(z)
                cutoff=ceil(12/float(ratio)+2)
                v=[(j,exp(-pi*float(ratio)**2*((j-z)**2-(j0-z)**2)))
                   for j in range(j0-cutoff,j0+cutoff+1)]
                unfolded=normalize([abs(sum(w*cexp(-2j*pi*((a*k)%q)/q)
                                             for a,w in v))**2 for k in range(q)])
                # Independently sum transformed aliases, including their center phases.
                direct=[]
                diagonal=[]
                for k in range(q):
                    fs=[a for a in range(-ceil(12*r)-q,ceil(12*r)+q+1) if a%q==k]
                    sx=[(a,exp(-pi*(a/r)**2)) for a in fs]
                    direct.append(abs(sum(w*cexp(-2j*pi*float((a*center)%1)) for a,w in sx))**2)
                    diagonal.append(sum(w*w for _,w in sx))
                actual=normalize(direct)
                assert sum(abs(x-y) for x,y in zip(actual,unfolded))<2e-10
                E=2*sum(exp(-pi*(q*j/r)**2/2) for j in range(1,32))
                tv=sum(abs(x-y) for x,y in zip(actual,normalize(diagonal)))/2
                assert tv<=E+2e-11
                checks+=1
    return checks


if __name__=="__main__":
    counts=(exact_midpoints(),one_dimensional())
    assert counts==(1638,275),counts
    print("PASS periodic Gaussian Fourier: exact midpoint pairs and independent 1D checks",counts)
