#!/usr/bin/env python3
"""Exact finite checks for a spectral-energy certificate, mathematical inputs only."""
from itertools import product
from fractions import Fraction as F
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def transpose(a):
    return tuple(zip(*a))


def mul(a,b):
    return tuple(tuple(dot(r,c) for c in transpose(b)) for r in a)


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def make_diag(diag):
    return tuple(tuple(x if j == i else 0 for j in range(len(diag)))
                 for i,x in enumerate(diag))


def independent():
    count = 0
    for k in range(1,5):
        for w in product((F(0),F(1,2),F(3,4),F(1)),repeat=k):
            for p in (1,2):
                diag = tuple(c/p for c in w for _ in range(p))
                D = make_diag(diag)
                assert trace(D) == sum(w)
                assert trace(mul(D,D)) == sum(c*c for c in w)/p
                assert max(diag) == max(w)/p
                count += 1
    return count


def correlated():
    rng = Random(20261130)
    vals = tuple(F(x,y) for x in range(-2,3) for y in range(1,4))
    count = 0
    for n in range(2,7):
        for p in (1,2):
            for _ in range(48):
                b = tuple(tuple(rng.choice(vals) for _ in range(n)) for _ in range(n))
                theta = mul(b,transpose(b))
                weights = tuple(rng.choice(vals) for _ in range(p))
                chosen = rng.sample(range(n),p)
                proj = tuple(tuple(w if j == i else F(0) for j in range(n))
                             for w,i in zip(weights,chosen))
                pb = mul(proj,b)
                C = mul(mul(proj,theta),transpose(proj))
                assert C == mul(pb,transpose(pb))
                assert trace(C) == sum(dot(r,r) for r in pb)
                assert trace(mul(C,C)) == sum(dot(r,s)**2 for r in pb for s in pb)
                count += 1
    return count


def optimizer():
    count = 0
    for a,b,m in product((F(1,100),F(1,3),F(1),F(6)),repeat=3):
        # a=sqrt(U), b=sqrt(V), m=operator norm.
        t = a/(b+2*m*a)
        assert 0 < 2*t*m < 1
        assert t*t*b*b/(1-2*t*m)-t*(2*a*b+2*m*a*a) == -a*a
        count += 1
    return count


if __name__ == "__main__":
    c = (independent(),correlated(),optimizer())
    assert c == (680,480,64), c
    print("PASS spectral-energy certificate: independent, correlated trace and optimizer", c)
