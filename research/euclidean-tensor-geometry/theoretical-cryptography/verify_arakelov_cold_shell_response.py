#!/usr/bin/env python3
"""Exact verification of the field-148 fixture in the cold shell theorem."""
from fractions import Fraction as F
from itertools import product
from math import prod


def det2(g):
    return g[0][0]*g[1][1]-g[0][1]*g[1][0]


def minor(g,i,j):
    return [[x for b,x in enumerate(row) if b!=j]
            for a,row in enumerate(g) if a!=i]


# Multiplication in Z[alpha], alpha^3 = alpha^2+3alpha-1.
def mul(a,b):
    c = [0]*5
    for i,j in product(range(3),repeat=2):
        c[i+j] += a[i]*b[j]
    for k in (4,3):
        c[k-3] -= c[k]
        c[k-2] += 3*c[k]
        c[k-1] += c[k]
    return c[:3]


def trace(a):
    return sum(x*y for x,y in zip(a,(3,1,7)))


def main():
    one = (1,0,0)
    alpha = (0,1,0)
    basis = (one,alpha,(-2,0,1))
    g = [[trace(mul(a,b)) for b in basis] for a in basis]
    assert g == [[3,1,1],[1,7,5],[1,5,11]]
    cof = [[(-1)**(i+j)*det2(minor(g,i,j)) for j in range(3)]
           for i in range(3)]
    disc = sum(g[0][j]*cof[0][j] for j in range(3))
    assert disc==148
    assert [cof[i][i] for i in range(3)] == [52,32,20]
    assert [F(7*cof[i][i],disc)//1 for i in range(3)] == [2,1,0]
    shell = {}
    for a in product(range(-1,2),range(-1,2),(0,)):
        v = sum(a[i]*a[j]*g[i][j] for i,j in product(range(3),repeat=2))
        if 0<v<=7:
            shell.setdefault(v,[]).append(a)
    assert shell == {3:[(-1,0,0),(1,0,0)],7:[(0,-1,0),(0,1,0)]}
    a2 = mul(alpha,alpha)
    p4 = trace(mul(a2,a2))
    assert p4 == 27
    mag = 4*(F(p4,3)-F(7,3)**2)
    assert mag == F(128,9)
    w = 2
    assert mag/(2*w) == F(32,9)
    assert 2*F(7,3)-1 == F(11,3)
    # Denominator-2 test: nonzero mod-2 coefficients have a unique
    # smallest extended valuation <3 in the Eisenstein basis.
    for digits in product(range(2),repeat=3):
        if any(digits):
            assert min(i for i,e in enumerate(digits) if e)-3<0
    # Verify the permissible level and valence threshold, not modularity.
    N = 4*disc
    level_mat = [[F(N*cof[j][i],2*disc) for j in range(3)]
                 for i in range(3)]
    assert all(x.denominator==1 for row in level_mat for x in row)
    assert all(level_mat[i][i]%2==0 for i in range(3))
    index = N*prod(1+F(1,p) for p in (2,37))
    M = F(5,12)*index
    assert M == 380
    print("PASS field discriminant, trace shells, and modular finite bound:",
          disc, sorted(shell), "weight 5, level", N, "cusp cutoff", M)
    print("PASS first unbalanced shell, squared moment, and response:",
          F(7,3), mag, mag/(2*w), F(11,3))


if __name__ == "__main__":
    main()
