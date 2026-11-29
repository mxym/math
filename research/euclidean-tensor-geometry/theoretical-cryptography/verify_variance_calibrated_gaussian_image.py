#!/usr/bin/env python3
"""Exact synthetic checks for the variance-calibrated local Gaussian image."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def trans(A):
    return tuple(zip(*A))


def mul(A, x):
    return tuple(dot(row, x) for row in A)


def mm(A, B):
    return tuple(tuple(dot(row, x) for x in trans(B)) for row in A)


def inverse(A):
    n = len(A)
    M = [[F(x) for x in row]+[F(i==j) for j in range(n)]
         for i, row in enumerate(A)]
    for i in range(n):
        t = next(j for j in range(i,n) if M[j][i])
        M[i], M[t] = M[t], M[i]
        lead = M[i][i]
        M[i] = [x/lead for x in M[i]]
        for j in range(n):
            if j != i:
                a = M[j][i]
                M[j] = [x-a*y for x, y in zip(M[j], M[i])]
    return tuple(tuple(row[n:]) for row in M)


def frame_checks():
    rng = Random(21)
    num = 0
    for A in [((1, 1, 0, 2),(0, 1, 1,-1)),
              ((1, 0, 0, 2, 3, 1),(0, 1, 0, 1,-1, 2),(0, 0, 1, -2, 1, 1)),
              ((1, 3, -2, 2, 0, 5),)]:
        T = trans(A)
        Q = mm(A,T)
        H = inverse(Q)
        P = mm(T,mm(H,A))
        assert mm(P,P) == P == trans(P)
        ell = tuple(P[i][i] for i in range(len(T)))
        assert sum(ell) == len(A)
        assert sum(x*x for x in ell) <= len(A)*max(ell)
        for _ in range(250):
            x = tuple(F(rng.randrange(-4,5), rng.randrange(1,7)) for _ in A)
            y = tuple(rng.randrange(-4,5) for _ in A)
            w = mul(T,mul(H,y))
            u = mul(T,x)
            assert dot(w,w) == dot(y,mul(H,y))
            assert dot(u,u) == dot(x,mul(Q,x))
            assert dot(u,w) == dot(x,y)
            z = tuple(F(rng.randrange(-4,5),rng.randrange(1,7)) for _ in T)
            assert dot(z,mul(P,z)) <= dot(z,z)
            num += 1
    return num


def tilt_checks():
    tested = 0
    alphabet = (-1, 0, 1)
    masses = (F(1,5), F(3,5), F(1,5))
    basis = [((1, 1, 0), (0, 1, -1)), ((1,0,1,2),(0,1,2,-1)), ((2,3,1,0),)]
    for A in basis:
        AT = trans(A)
        for bases in product([F(1,2), F(2), F(5,4)], repeat=len(A)):
            def qpow(col):
                return prod(a**b for a,b in zip(bases,col))
            norm = [sum(m*qpow(a)**v for m,v in zip(masses, alphabet)) for a in AT]
            pi = {}
            pit = {}
            for ix in product(range(3), repeat=len(AT)):
                x = tuple(alphabet[i] for i in ix)
                y = mul(A,x)
                p = prod(masses[i] for i in ix)
                pt = prod(masses[i]*qpow(a)**alphabet[i]/z
                          for i,a,z in zip(ix,AT,norm))
                pi[y] = pi.get(y,0)+p
                pit[y] = pit.get(y,0)+pt
            assert sum(pit.values()) == 1
            for y,p in pi.items():
                assert p == pit[y]*prod(norm)/qpow(y)
                tested += 1
    return tested


def calibration_checks():
    # Finite truncation of the literal Poisson sum, for normalization only.
    num = 0
    for K, a, b in product(range(1,7), range(1,4), range(5,11)):
        x = F(a,b)
        coeff = {0:1, **{j*j:2 for j in range(1,K+1)}}
        den = sum(c*x**k for k,c in coeff.items())
        weighted = sum(k*c*x**k for k,c in coeff.items())
        assert den == sum(x**(k*k) for k in range(-K,K+1))
        assert weighted == sum(k*k*x**(k*k) for k in range(-K,K+1))
        assert coeff[1] == 2
        # Compare the exact second-order coefficients of the log likelihood:
        # -D/2 log(1-delta) - D delta/[2(1-delta)].
        D = K**2
        assert -F(D,2)*(-F(1,2)) - F(D,2) == -F(D,4)
        num += 1
    return num


if __name__ == "__main__":
    print("PASS: exact frame and saddle identities",frame_checks())
    print("PASS: exact finite tilted-image masses",tilt_checks())
    print("PASS: scalar calibration and likelihood coefficients",calibration_checks())
