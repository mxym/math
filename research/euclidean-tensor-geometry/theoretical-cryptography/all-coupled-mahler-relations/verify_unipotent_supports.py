#!/usr/bin/env python3
"""Exact finite controls for unipotent supports and common-slope normalization."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd
from random import Random


def eye(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))


def matmul(A, B):
    return tuple(tuple(sum(a*b for a, b in zip(row, col))
                       for col in zip(*B)) for row in A)


def matpow(A, n):
    P = eye(len(A))
    while n:
        if n & 1:
            P = matmul(P, A)
        A = matmul(A, A)
        n //= 2
    return P


def apply(A, u):
    return tuple(sum(a*b for a, b in zip(row, u)) for row in A)


def diff(u, v):
    return tuple(a-b for a, b in zip(u, v))


def canonical(S):
    u = min(S)
    return {diff(v, u) for v in S}


def support_checks():
    # Exhaust all small two-coordinate Laurent supports, then include
    # higher unipotent Jordan flags and deliberately fixed affine fibres.
    checked = yes = 0
    rng = Random(299083)
    matrices = [((1, k), (0, 1)) for k in (-3, -1, 0, 1, 3)]
    grid = tuple(product((-1, 0, 1), repeat=2))

    def check(A, S):
        lhs = canonical(S) == canonical({apply(A, u) for u in S})
        D = {diff(u, v) for u in S for v in S}
        rhs = all(apply(A, v) == v for v in D)
        assert lhs == rhs
        for v in D:
            orbit = v
            for _ in range(8):
                orbit = apply(A, orbit)
                if orbit == v:
                    assert apply(A, v) == v
        return lhs

    for A in matrices:
        for n in range(1, 6):
            for S in combinations(grid, n):
                yes += check(A, S)
                checked += 1
    for n in range(3, 6):
        for trial in range(80):
            A = tuple(tuple((i == j) + (rng.randrange(-2, 3) if i < j else 0)
                            for j in range(n)) for i in range(n))
            u = tuple(rng.randrange(-3, 4) for _ in range(n))
            if trial % 2:
                S = {tuple(x+j*(i == 0) for i, x in enumerate(u))
                     for j in range(-2, 3)}
            else:
                S = {u} | {tuple(rng.randrange(-3, 4) for _ in u) for _ in range(6)}
            yes += check(A, S)
            checked += 1
    return checked, yes


def slope_checks():
    count = proper = 0
    for n in range(2, 6):
        for p in (2, 3, 5):
            for a in (0, 1, 2):
                for seed in (1, 3, 6, 11):
                    # Integer signed coupling with eigenvalue p^a and
                    # genuinely rational normalized nilpotent part for a>0.
                    M = tuple(tuple((p**a if i == j else 0)
                                    + ((seed+i-j) if i < j else 0)
                                    for j in range(n)) for i in range(n))
                    C = tuple(tuple(F(v,p**a) for v in row) for row in M)
                    J = tuple(tuple(v - (i == j) for j, v in enumerate(row))
                              for i, row in enumerate(C))
                    assert matpow(J, n) == tuple((0,)*n for _ in range(n))
                    D = 1
                    for j in range(1, n):
                        for row in matpow(J, j):
                            for v in row:
                                D = D*v.denominator // gcd(D,v.denominator)
                    d = D*factorial(n-1)
                    # Verify the explicit binomial divisibility termwise.
                    choose = 1
                    for j in range(1, n):
                        choose = choose*(d-j+1)//j
                        assert all((choose*v).denominator == 1
                                   for row in matpow(J, j) for v in row)
                    P = matpow(C, d)
                    assert all(v.denominator == 1 for row in P for v in row)
                    # Don't expand the huge p^(ad); test its modular
                    # compatibility separately and before taking inverse.
                    for mod in (7, 11, 17, 19):
                        def modular_power(A, k):
                            R=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
                            def mul(L, V):
                                return tuple(tuple(sum(x*y for x,y in zip(r,c))%mod
                                                   for c in zip(*V)) for r in L)
                            while k:
                                if k&1: R=mul(R,A)
                                A=mul(A,A)
                                k//=2
                            return R
                        assert modular_power(M,d) == tuple(tuple(int(v)*pow(p,a*d,mod)%mod
                                                                  for v in row) for row in P)
                    count += 1
                    proper += any(v.denominator>1 for row in C for v in row)
    return count,proper


def formal_checks():
    # Exact truncated units in F_p[t]. Compare signed coupled multiplication
    # to substitution after a common p-power, on nonspecialized indeterminate t.
    count = 0
    for p in (2, 3, 5):
        for b in (3, 4, 5):
            if b in (p,p*p):
                continue
            size = 22
            one = (1,)+(0,)*(size-1)
            rng = Random(691+10*p+b)
            def mul(u,v):
                return tuple(sum(u[j]*v[i-j] for j in range(i+1))%p
                             for i in range(size))
            def invert(u):
                y=[1]
                for i in range(1,size):
                    y.append(-sum(u[j]*y[i-j] for j in range(1,i+1))%p)
                assert mul(u,y)==one
                return tuple(y)
            def power(u,k):
                if k<0: u,k=invert(u),-k
                y=one
                while k:
                    if k&1: y=mul(y,u)
                    u=mul(u,u)
                    k//=2
                return y
            def sub(u,k):
                return tuple(u[i//k] if i%k==0 else 0 for i in range(size))
            for _ in range(8):
                U=(1,)+tuple(rng.randrange(p) for i in range(size-1))
                V=(1,)+tuple(rng.randrange(p) for i in range(size-1))
                for a,c,d in product((0,1,2),(-3,0,2),(-2,-1,3)):
                    L=mul(power(sub(U,b),c*p**a), power(sub(V,b),d*p**a))
                    R=mul(power(sub(U,b*p**a),c),power(sub(V,b*p**a),d))
                    assert L == R
                    count += 1
    return count


print("Unipotent support configurations / translation associates:",*support_checks())
print("Common-slope integral powers / initially nonintegral:",*slope_checks())
print("Truncated formal Frobenius-signed-product identities:",formal_checks())
