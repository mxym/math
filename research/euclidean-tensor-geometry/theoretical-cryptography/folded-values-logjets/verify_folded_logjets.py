#!/usr/bin/env python3
"""Exact written folds and Euler log-jet comparisons without floating point."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def add(A, B, c=1):
    C = dict(A)
    for k, v in B.items():
        C[k] = C.get(k, 0) + c * v
    return {k: v for k, v in C.items() if v}


def fold(A, b, weight):
    C = {}
    for n, v in A.items():
        h = 0
        while n % b == 0:
            n //= b
            h += 1
        C = add(C, {n: F(v, weight**h)})
    return C


def label_jet(A, j, n):
    return -sum(m * v for m, v in A.items() if n % m == 0) * n**(j - 1)


def solution_jet(A, b, weight, j, cap):
    arr = [0] * (cap + 1)
    lam = weight * b**j
    for n in range(1, cap + 1):
        arr[n] = label_jet(A, j, n) + (lam * arr[n//b] if n % b == 0 else 0)
    return arr


def test_folds():
    good = bad = coefficients = 0
    for b, tau, k in product(range(2, 6), range(1, 7), range(1, 5)):
        G = {1: k, b: -k, b + 1: 1, b**2: k + 1, 2*b + 1: -k}
        E = add(G, {b*m: v for m,v in G.items()}, -tau)
        assert not fold(E, b, tau)
        H = add(E, {b**2: 1})
        assert fold(H, b, tau) == {1: F(1,tau**2)}
        good += 1
        bad += 1
        for j in range(1, 6):
            arr = solution_jet(E, b, tau, j, 96)
            for n in range(1, 97):
                assert arr[n] == label_jet(G,j,n)
                coefficients += 1
    return good,bad,coefficients


def test_equal_twists():
    checked = 0
    for b, j, ell in product(range(2, 6), range(1, 4), range(1, 4)):
        # The two labels have the identical affine scalar multiplier.
        tau = b**ell
        assert tau * b**j == b**(j+ell)
        A = {1: 1}
        assert fold(A,b,tau) == fold(A,b,1) == {1:1}
        f = solution_jet(A,b,tau,j,96)
        g = solution_jet(A,b,1,j+ell,96)
        n = next(n for n in range(2,10) if n%b)
        # Independent first two suitable coefficient rows distinguish the orders.
        assert f[1]*g[n] != f[n]*g[1]
        assert f[b*b] - tau*b**j*f[b] == label_jet(A,j,b*b)
        assert g[b*b] - tau*b**j*g[b] == label_jet(A,j+ell,b*b)
        checked += 1
    return checked


def primitive_root_order(n):
    for k in range(1,2000):
        p = n*k+1
        if p <= 1024 or any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        for a in range(2,p):
            g=pow(a,k,p)
            if all(pow(g,j,p)!=1 for j in range(1,n)):
                return p,g
    raise AssertionError(n)


def test_phases():
    checked=0
    for b, step in product(range(2, 6), range(2, 8)):
        n = b*step
        p,g=primitive_root_order(n)
        roots=[pow(g,j,p) for j in range(n)]
        for m in range(0,n,b):
            xi = [k for k in range(n) if (k*b-m)%n == 0]
            assert len(xi)==b
            for j in range(1,7):
                for h in range(1,41):
                    direct = 0 if h%b else -pow(h//b,j-1,p)*pow(roots[m],-(h//b),p)
                    split = -pow(b,-j,p)*pow(h,j-1,p)*sum(pow(roots[k],-h,p) for k in xi)
                    assert (split-direct)%p==0,(b,step,m,j,h)
                    checked+=1
    return checked


if __name__=="__main__":
    print("Zero-fold gauges / nonzero perturbations / exact log-jet gauge coefficients:",*test_folds())
    print("Mixed derivative-order panels with equal scalar twist:",test_equal_twists())
    print("Exact torsion partial-fraction pullback coefficients:",test_phases())
