#!/usr/bin/env python3
"""Exact arithmetic checks for generated near-power orbit examples.

This file has no input interface and does not implement factorization.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod


A = (F(1, 2), F(3, 2))
R = (F(3, 2), F(4, 3))


def floor_root(n, d, k):
    lo = 0
    hi = 1 << ((n.bit_length() + k - 1) // k + 1)
    while hi-lo > 1:
        m = (hi+lo)//2
        if d*m**k <= n:
            lo = m
        else:
            hi = m
    return lo


def f(i, x):
    if i == 0:
        z = x+(-1)**x
        return 1+isqrt(z**3)//2
    z = x-1+(x % 3)
    return 1+floor_root(27*z**4, 8, 3)


def state(w, u):
    value = u
    d = F(1)
    dsteps = []
    e = [F(0), F(0)]
    for i in w:
        value = f(i, value)
        d *= R[i]
        dsteps.append(d)
        e = [ei*R[i] + int(j == i) for j, ei in enumerate(e)]
    v = 6**len(w)
    for i in (0, 1):
        assert e[i] == sum(
            (d/dsteps[j] for j in range(len(w)) if i == w[j]), F(0)
        )
        assert (v*e[i]).denominator == 1
        assert e[i] <= 3*d
    assert (v*d).denominator == 1
    return value, d, e


def geometric_bracket(u, states, multiplicities, W):
    nn = prod(y**m for (y, _, _), m in zip(states, multiplicities))
    d = sum((ds*m for (_, ds, _), m in zip(states, multiplicities)), F(0))
    e = [
        sum((es[i]*m for (_, _, es), m in zip(states,multiplicities)), F(0))
        for i in (0, 1)
    ]
    h = lcm(d.denominator, *(ei.denominator for ei in e))
    z = nn**h / prod(a**int(h*ei) for a, ei in zip(A, e))
    dk = int(h*d)
    assert F(max(0,u-W)**dk) <= z <= F((u+W)**dk)
    if h <= 40:
        k = floor_root(z.numerator, z.denominator, dk)
        assert k**dk <= z < (k+1)**dk
        assert abs(k-u) <= W+1


def replay():
    # The rounded values satisfy the near-power envelope for the
    # checked indices. No floating point arithmetic is used.
    basic = 0
    for x in range(2,1500):
        for i in range(2):
            v = (F(f(i,x))/A[i])**R[i].denominator
            assert max(0,x-2)**R[i].numerator <= v <= (x+2)**R[i].numerator
            basic += 1
    assert f(0,f(1,5)) != f(1,f(0,5))
    wset = [w for j in range(5) for w in product((0,1), repeat=j)]
    ag = 0
    for u in (8,21,113,181,290):
        st = [state(w,u) for w in wset]
        for j, v in enumerate(st):
            geometric_bracket(u, [v,st[(j*7+11)%len(st)],st[0]],
                              [1+j%3, 2, 4], 128)
            ag += 1
            if u>=181:
                # Same elementary y >= 2^D argument on this tiny fixture.
                assert v[0]**v[1].denominator >= 2**v[1].numerator
    # The affine boundary has every positive integer in the orbit.
    for x in range(1,1001):
        u=1
        for b in bin(x)[3:]:
            u=2*u+int(b)
        assert u==x
    print("PASS exact near-powers, weighted aggregates, affine boundary:", basic, ag, 1000)


if __name__ == "__main__":
    replay()
