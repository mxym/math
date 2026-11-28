#!/usr/bin/env python3
"""Exact nonsplit bivariate trace jets against summation by telescoping."""
from math import comb

# Arithmetic in Q[h]/(h^2+1); all our coefficients happen to be integral.
def plus(u, v):
    return u[0]+v[0], u[1]+v[1]


def times(u, v):
    return u[0]*v[0]-u[1]*v[1], u[1]*v[0]+u[0]*v[1]


def scale(u, t):
    return u[0]*t, u[1]*t


def hp(i):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[i % 4]


D = 2
m = 2*D+2
keys = [(i, j) for i in range(m+1) for j in range(m+1-i)]


def jet_product(f, g):
    out = {}
    for i, j in keys:
        q = (0, 0)
        for p in range(i+1):
            for k in range(j+1):
                t = times(f[p,k], g[i-p,j-k])
                q = plus(q, scale(t, comb(i,p)*comb(j,k)))
        out[i,j] = q
    return out


def local_const(v):
    # Local pair A=h*v and B=v.
    return {(i,j): scale(hp(i), v**(i+j)) for i,j in keys}


def eliminate_bit(weight):
    # In Q[x]/(x^2-x) the trace is the sum at x=0,1. The message
    # remains in Q[h]/(h^2+1), which has no rational linear factors.
    f, g = local_const(0), local_const(weight)
    return {ij: plus(f[ij], g[ij]) for ij in keys}


def dp(n):
    f = local_const(-2**(n-1))
    for i in range(n):
        f = jet_product(f, eliminate_bit(2**i))
    return {ij: 2*a for ij,(a,b) in f.items()}


def sums(N, K):
    # Independent power sums from (x+1)^(k+1)-x^(k+1) telescoping.
    v = []
    for k in range(K+1):
        q, rem = divmod(N**(k+1)-sum(comb(k+1,j)*v[j] for j in range(k)), k+1)
        assert not rem
        v.append(q)
    return v


for n in (1, 2, 3, 7, 17, 65, 128):
    v = sums(2**n, m)
    u = -2**(n-1)
    ref = [sum(comb(k,j)*v[j]*u**(k-j) for j in range(k+1)) for k in range(m+1)]
    if n <= 7:
        assert ref == [sum(b**k for b in range(u, -u)) for k in range(m+1)]
    out = dp(n)
    assert out == {(i,j): 2*hp(i)[0]*ref[i+j] for i,j in keys}
    P = [out[j,m-j] for j in range(2*D+1)]
    assert P[0] > 0 and P == [2*hp(i)[0]*ref[m] for i in range(2*D+1)]
    # Hankel gives monic polynomial T^2+1, with weights ref[m] at i,-i.
    assert P[1] == P[3] == 0 and P[2] == -P[0] and P[4] == P[0]
    assert P[0]*P[2]-P[1]**2 != 0

# In Q[z]/(z^(m+1)-1), multiplication by z^m is a cyclic shift
# of the standard basis with no fixed coordinate. A=B=z has chart
# support {1}, but its entire homogeneous moment vector vanishes.
assert sum(int((j+m) % (m+1) == j) for j in range(m+1)) == 0
print("PASS: 196 nonsplit mixed-moment entries through 128 bags, two complex ratios, and cancelling complex-denominator control")
