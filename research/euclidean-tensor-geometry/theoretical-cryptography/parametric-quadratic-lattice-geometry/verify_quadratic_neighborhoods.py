#!/usr/bin/env python3
"""Exact nearest and short-vector rank checks in anisotropic metrics."""
from fractions import Fraction as Q
from math import isqrt
from random import Random


def nint(x):
    x=Q(x)+Q(1,2)
    return x.numerator//x.denominator


def shift(i,x,z,mu):
    return x[i]+sum(mu[j][i]*(x[j]-z[j]) for j in range(i+1,len(x)))


def norm2(x,z,w,mu):
    return sum(w[i]*(shift(i,x,z,mu)-z[i])**2 for i in range(len(w)))


def babai(x,mu):
    z=[0]*len(x)
    for i in range(len(x)-1,-1,-1):
        z[i]=nint(shift(i,x,z,mu))
    return z


def scan(x,w,mu,bound):
    r=len(w)
    z=[0]*r
    def go(i,R):
        if i<0:
            yield tuple(z)
            return
        c=shift(i,x,z,mu)
        Z=R/w[i]
        radius=isqrt(Z.numerator//Z.denominator)+1
        m=c.numerator//c.denominator
        for v in range(m-radius,m+radius+2):
            e=w[i]*(c-v)**2
            if e<=R:
                z[i]=v
                yield from go(i-1,R-e)
    yield from go(r-1,bound)


def rank(vs):
    rows={}
    for a in vs:
        a=list(map(Q,a))
        for i in sorted(rows):
            c=a[i]
            if c:
                a=[x-c*y for x,y in zip(a,rows[i])]
        for i,c in enumerate(a):
            if c:
                rows[i]=[x/c for x in a]
                break
    return len(rows)


def run():
    rng=Random(97164)
    n_panels=sites=short_panels=shorts=0
    for r in (2,3):
        for t in (2,3,5):
            for p in (1,2,3):
                w=[Q(t**(p*i)) for i in range(r)]
                z0=[Q(0)]*r
                for _ in range(9):
                    mu=[[Q(rng.randrange(-4,5),8) if i<j else Q(0)
                         for i in range(r)] for j in range(r)]
                    x=[Q(rng.randrange(0,13),12) for i in range(r)]
                    cap=norm2(x,babai(x,mu),w,mu)
                    nearest=list(scan(x,w,mu,cap))
                    assert nearest
                    es=[norm2(x,z,w,mu) for z in nearest]
                    best=min(es)
                    for z,e in zip(nearest,es):
                        if e==best:
                            assert max(map(abs,z))<=8
                            sites+=1
                    n_panels+=1

                    axes=[tuple(int(i==j) for i in range(r)) for j in range(r)]
                    limits=sorted({norm2(z0,z,w,mu) for z in axes}|{Q(rng.randrange(1,9),2)})
                    for L2 in limits:
                        vs=list(scan(z0,w,mu,L2))
                        us=[v for v in vs if max(map(abs,v))<=8]
                        assert rank(vs)==rank(us)
                        shorts+=len(vs)
                        short_panels+=1
    print("nearest panels, all closest sites, short-span panels, short vectors:",
          n_panels,sites,short_panels,shorts)


if __name__=="__main__":
    run()
