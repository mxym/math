#!/usr/bin/env python3
"""Exact finite checks for arakelov-quadratic-short-line.md."""
from fractions import Fraction as F
from math import prod
from random import Random


def exp_lower(a, terms=32):
    a = F(a)
    assert a >= 0
    term = out = F(1)
    for j in range(1, terms+1):
        term *= a/j
        out += term
    return out


def pack_log(c, radius_squared):
    # c>log(1+2 sqrt(radius_squared)).
    return (exp_lower(c)-1)**2 > 4*radius_squared


def constants():
    L, a = F(3,2), F(73,100)
    r, U, ell = F(31,100), F(127,1000), F(8,100)
    assert pack_log(F(124,100), L)
    assert pack_log(F(3,2), 2) and pack_log(F(3), 11)
    h = F(9,16) / exp_lower(F(26,100)*6)
    assert h < 1-1/exp_lower(U)
    assert h+F(5,64) < 1
    assert F(9,2)*18/(18-F(2,3)) < 5
    exp_neg_radius_lower = 1-r+r*r/2-r*r*r/6
    assert a < exp_neg_radius_lower
    assert U/3 < exp_neg_radius_lower-1+r
    assert ell < (1-U)*(1-2*U/a**4)
    assert 2*U/(a**4*ell) < 12
    assert F(9,16)*(4+F(4,17)+F(2,17**2)) < 3
    assert 36/exp_lower(F(15)) < F(1,1000)
    assert L**6 > 11
    assert 1/(a**3*ell) < 33 and a/(a-F(1,9)) < F(6,5)
    assert (3*a-F(1,3))*6 > 11 and 3*a*6*11 > 2
    assert 11**2+F(22,11)+F(2,11**2) < 124
    assert F(1,2)*F(6,5)*124 < 75
    assert 3*(a*11-1)-3 > 18 and 18*(a*11-1)>1
    assert F(7425*6*6)/exp_lower(F(108), 8) < F(1,1000)


def weighted_house_checks():
    rng = Random(592117)
    L = F(3,2)
    count = 0
    for d in range(6, 35, 2):
        m = d//2
        budget = m*L
        threshold = F(d,4)*L*(d*L/(d-1))**(d-1)
        assert F(2,d)*threshold >= L**d
        for tag in range(m):
            eq = [budget/(d-1) if i == tag else 2*budget/(d-1) for i in range(m)]
            assert sum(eq) == budget
            assert budget*prod(eq)**2/eq[tag] == threshold
            for _ in range(40):
                w = [F(rng.randrange(1,300),rng.randrange(1,50)) for i in range(m)]
                w = [x*budget/sum(w) for x in w]
                assert budget*prod(w)**2/w[tag] <= threshold
                count += 1
    return count


def dihedral_checks():
    n = 0
    for ell in (3, 5, 7, 11, 13, 17, 19, 23):
        g = [(r,b) for r in range(ell) for b in range(2)]
        identity = (0,0)
        mul = lambda x,y: ((x[0]+(-1)**x[1]*y[0])%ell, (x[1]+y[1])%2)
        inverse = lambda x: next(y for y in g if mul(x,y)==identity)
        reflection = (0,1)
        conjugates = {mul(mul(x,reflection),inverse(x)) for x in g}
        assert conjugates == {(r,1) for r in range(ell)}
        for u in conjugates:
            for v in conjugates:
                if u == v:
                    continue
                assert {identity,u}&{identity,v} == {identity}
                n += 1
    return n


if __name__ == "__main__":
    constants()
    print("PASS exact margin, weight cases, distinct reflection pairs:",
          weighted_house_checks(), dihedral_checks())
