#!/usr/bin/env python3
"""Synthetic exact identities for the fair-bit Gaussian envelopes."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod
import mpmath as mp

rng=Random(811424)


def geom():
    k=0
    for b in (1,2,4,5,7):
        L=1<<b
        eta=F(1,L);u=1-eta
        x=u**L
        assert mp.e**-2<=mp.mpf(x.numerator)/x.denominator<=mp.e**-1
        for j in (0,L//2,L-1):
            c=(1-u)*u**j/(1-x)
            for m in (0,1,3):
                p=(1-x)*x**m*c
                assert p==(1-u)*u**(L*m+j)
                if j+L*m>0:
                    two=(1-(1-u)/(1+u))*F(1,2)*(1-u)*u**(j+L*m-1)
                    assert two==(1-u)/(1+u)*u**(j+L*m)
                k+=1
    return k


def conv(x):
    return mp.mpf(x.numerator)/int(x.denominator)


def scalar():
    k=0
    for a in (F(1,13),F(1,64),F(1,1024),F(1,2**80)):
        h=1
        while 64*F(1,h*h)>a:h*=2
        eta=F(1,h)
        assert 64*eta*eta<=a and 64*(2*eta)**2>a
        u=1-eta
        for s in (F(-1,2),F(-2,5),F(0),F(2,7),F(1,2)):
            for q in (-10*h,-h,-h//4,-1,0,1,h//4,h,10*h):
                w=-mp.pi**2*conv(a*(q-s)**2)-abs(q)*mp.log(conv(u))
                assert w<=mp.log(2)
                k+=1
        if a>=F(1,1024):
            z=conv(a)
            for t in (mp.mpf("0.13"),mp.mpf("0.41")):
                P=mp.fsum(mp.exp(-mp.pi**2*z*(j-t)**2) for j in range(-130,131))
                roundoff=2*mp.fsum(mp.exp(-j*j/z)*mp.cos(2*mp.pi*j*t) for j in range(1,12))
                assert abs(P*mp.sqrt(mp.pi*z)-1-roundoff)<mp.mpf("1e-55")
    return k


def tail():
    mu=F(1,3)
    a,b=F(2),F(10)**60
    y0,y1=F(2,7),F(1,2)
    phi=lambda z:a*(z[0]-y0+mu*z[1])**2+b*(z[1]-y1)**2
    S=list(product(range(-5,6),repeat=2))
    roots={p:min((phi(x),x) for x in S if tuple(v%2 for v in x)==p)
           for p in product(range(2),repeat=2)}
    m=min(v for v,x in roots.values())
    assert m>b/4 and m<b/4+1
    count=0
    for p,(E,x) in roots.items():
        for z in product(range(-4,5),repeat=2):
            xp=tuple(a+2*b for a,b in zip(x,z))
            V=phi(xp)
            assert V>=E
            D=4*(a*(z[0]+mu*z[1])**2+b*z[1]**2)
            assert D/4<=V-m
            B,d=15,2
            kap=F(1,2**d*B*d*d)/F(3,2)**(2*d)
            H=sum(abs(v) for v in z)
            assert V-m>=kap*H*H
            e=F(1,2**20)
            assert e*e<=kap
            ratio=-mp.pi**2*conv(V-m)-H*mp.log(1-conv(e))
            assert ratio<=mp.log(2)
            count+=1
    return count


def cancel():
    tracked=0
    prop=[F(1,6),F(1,3),F(1,2)]
    tail=[F(1,4),F(2,7),F(3,5)]
    Mt=max(t/p for t,p in zip(tail,prop))+1
    rows=[tuple([F(rng.randrange(1,20),20) for x in range(5)] for j in range(2)) for c in range(3)]
    A=max(sum(a) for a,b in rows)+1
    B=max(sum(b) for a,b in rows)+1
    for c,(a,b) in enumerate(rows):
        u,v=sum(a),sum(b)
        for r,s in product(range(5),repeat=2):
            trial=prop[c]*a[r]/u*b[s]/v
            accept=(tail[c]/(Mt*prop[c]))*(u/A)*(v/B)
            assert 0<accept<=1
            assert trial*accept==tail[c]*a[r]*b[s]/(Mt*A*B)
            tracked+=1
    return tracked


if __name__=="__main__":
    mp.mp.dps=65
    print("PASS rational geometric blocks / scalar bounds / residual envelopes / exact correction =",
          geom(),scalar(),tail(),cancel())
