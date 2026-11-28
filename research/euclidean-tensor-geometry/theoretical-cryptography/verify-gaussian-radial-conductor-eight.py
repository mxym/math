#!/usr/bin/env python3
"""Exact finite checks for the conductor-shell cutoff proof; no input."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

rng = Random(173318)
getcontext().prec = 70


def atan_bound(x, n):
    s = sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(n))
    t = s+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,t),max(s,t)


def pi_bounds():
    a,b = atan_bound(F(1,5),45)
    c,d = atan_bound(F(1,239),30)
    return 16*a-4*d,16*b-4*c


def e_bounds(x,n=90):
    tot,v = F(1),F(1)
    for i in range(1,n+1):
        v *= x/i
        tot += v
    u = v*x/(n+1)
    assert 0<=x<n+2
    return tot, tot+u/(1-x/(n+2))


def constants():
    lo,hi = pi_bounds()
    assert F("3.14159")<lo<hi<F("3.14160")
    def z_bound(t):
        return 1/e_bounds(hi*t*t)[1],1/e_bounds(lo*t*t)[0]
    l,h = z_bound(F(1))
    assert F(".043")<l<h<F(".04322")
    assert sum(F("1.086")**-j for j in range(8))<2*lo
    assert F(".087")*(6+22/F("1.086")**5)<2
    assert h*2< F(1,7)
    upper = lambda z: 1+2*z/(1-z**3)
    assert upper(F(".04322"))<F("1.087")
    assert F("1.087")**8-1<F(".95")
    assert z_bound(F(13,10))[1]<F(1,200)
    assert F(13,10)**8*(upper(F(1,200))**8-1)<F(".68")
    assert z_bound(F(17,10))[1]<F(1,8000)
    assert F(2)/(1-F(1,8000)**3)<F("2.001")
    assert 8*F("2.001")*(1+F("2.001")/8000)**7<17
    assert F(13,20)**8+F(257,256)*F(".95")<1
    assert F(17,20)**8+F(257,256)*F(".68")<1
    assert lo*F(17,20)**2*3>6
    assert e_bounds(F(6))[0]>300
    assert F(17,16)*257<274
    assert 4*lo*F(17,20)**2-4>0
    assert upper(z_bound(F(2))[1])<F("1.00001")
    assert 2*(F("1.00001")/F("1.086"))**9<1
    return lo, hi


def ramanujan_rows():
    n = 0
    for p,e,d in ((2,3,2),(3,2,2),(2,2,3),(5,2,1)):
        D0, step = p**e, p**(e-1)
        vecs = list(product(range(D0),repeat=d))
        content = {x:max(j for j in range(e+1) if all(a % p**j==0 for a in x)) for x in vecs}
        for r in range(1,e+1):
            chars = [a for a in vecs if content[a]==e-r]
            for x in vecs:
                poly = [0]*D0
                for a in chars:
                    poly[sum(b*c for b,c in zip(x,a)) % D0] += 1
                # Modulo the degree-(p-1)step cyclotomic polynomial of p^e.
                for j in range(step):
                    a = poly[(p-1)*step+j]
                    for k in range(p):
                        poly[k*step+j] -= a
                expected = (p**(d*r) if content[x]>=r else 0)-(p**(d*(r-1)) if content[x]>=r-1 else 0)
                assert poly[0]==expected and not any(poly[1:])
                n += 1
    return n


def inversion_rows():
    n = 0
    for limits in ((3,),(1,2),(2,2,1)):
        levels = list(product(*(range(e+1) for e in limits)))
        inds = [j for j in levels if j!=limits]
        for _ in range(80):
            factors = {i:F(2)**rng.randrange(-3,5)*F(3)**rng.randrange(-2,3) for i in inds}
            # Formal (possibly signed) intensity -log factors: verify the product-order algebra.
            transform = {r: prod(factors[i] for i in inds if any(x<y for x,y in zip(i,r)))
                         for r in levels}
            zeta = {r:transform[limits]/transform[r] for r in levels}
            recover = {}
            for j in reversed(levels):
                recover[j] = zeta[j]/prod(value for k,value in recover.items()
                   if all(x<=y for x,y in zip(j,k)))
            assert recover[limits]==1
            assert all(recover[j]==factors[j] for j in inds)
            repaired = {j: factors[j]*min(F(1),1/factors[j]) for j in inds}
            assert all(repaired[j]<=1 for j in inds)
            assert prod(min(F(1),1/factors[j]) for j in inds)*prod(max(F(1),factors[j]) for j in inds)==1
            n += 1
    return n


def diagnostic_theta(lo,hi):
    pi = D(lo.numerator)/D(lo.denominator)
    def theta(t):
        if t>1:
            return t*theta(1/t)
        return 1+sum(2*(-pi*(n/t)**2).exp() for n in range(1,14))
    n = 0
    for p in (2,3,5,7,11):
        for a in range(6,17):
            t = D(a)/D(10)
            u,v = theta(t/p)/theta(t), theta(p*t)/(p*theta(t))
            assert u**8+v**8>1+D(p)**(-8)
            h = 1/t
            u2,v2 = theta(h/p)/theta(h), theta(p*h)/(p*theta(h))
            assert abs(u-v2)+abs(v-u2)<D("1e-66")
            if a==10:
                assert u**9+v**9<1+D(p)**(-9)
            n += 1
    return n


if __name__=="__main__":
    lo,hi = constants()
    print("PASS the exact rational constants for the continuous cutoff proof")
    print("PASS finite conductor-shell character rows:",ramanujan_rows())
    print("PASS product-order inversion and minimal correction rows:",inversion_rows())
    print("PASS high-precision theta diagnostics (not used in proof):",diagnostic_theta(lo,hi))
