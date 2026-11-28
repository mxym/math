#!/usr/bin/env python3
"""Affine plane sections and cubic Gram fibres, entirely in exact arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from random import Random


def nt(n):
    return sum(1+(d*d != n) for d in range(1,isqrt(n)+1) if n%d == 0)


rng = Random(2811)
norm_checks = fibres = displaced = 0
for i in range(120):
    a,c = rng.randrange(1,15),rng.randrange(1,15)
    bmax = isqrt(4*a*c-1)
    b = rng.randrange(-bmax,bmax+1)
    d,e,f = (rng.randrange(-19,20) for _ in range(3))
    D = 4*a*c-b*b
    h1,h2 = -2*c*d+b*e,b*d-2*a*e
    x0,y0 = Q(h1,D),Q(h2,D)

    def affine(x,y):
        return a*x*x+b*x*y+c*y*y+d*x+e*y+f

    minimum = affine(x0,y0)
    hist = Counter()
    for x,y in product(range(-11,12),repeat=2):
        u,v = D*x-h1,D*y-h2
        n = affine(x,y)
        z1,z2 = 2*a*u+b*v,v
        norm = z1*z1+D*z2*z2
        assert Q(norm) == 4*a*D*D*(n-minimum)
        hist[norm] += 1
        norm_checks += 1
    for n,count in hist.items():
        if n == 0:
            assert count == 1
        elif count > 6:
            assert count <= 6*nt(n)
        fibres += 1
    displaced += (x0.denominator > 1 or y0.denominator > 1)
assert displaced > 100


def rotation(a,b,c,d):
    return ((a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)),
            (2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b)),
            (2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d))


def det(M):
    (a,b,c),(d,e,f),(g,h,i) = M
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


scales = points = matrices = 0
for ell in range(1,100,2):
    side = isqrt(ell)
    opts = range(-side,side+1)
    seen = Counter()
    for q in product(opts,repeat=4):
        if sum(a*a for a in q) != ell:
            continue
        M = rotation(*q)
        assert det(M) == ell**3
        for i,j in product(range(3),repeat=2):
            assert sum(M[k][i]*M[k][j] for k in range(3)) == (i==j)*ell**2
        seen[M] += 1
    assert set(seen.values()) == {2}
    assert len(seen) == 4*sum(d for d in range(1,ell+1) if ell%d == 0)
    assert len(seen) >= 4*ell
    scales += 1
    points += sum(seen.values())
    matrices += len(seen)
print("affine panels / nonintegral centers / exact norm identities / level checks / odd scales / quaternions / oriented frames:",
      120,displaced,norm_checks,fibres,scales,points,matrices)
