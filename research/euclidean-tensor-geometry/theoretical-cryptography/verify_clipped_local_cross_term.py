#!/usr/bin/env python3
"""Exact finite checks for FactorClippedLocalCrossTerm.md, using the standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def parity(x):
    return x.bit_count() & 1


def code_count(j):
    length = 2*j
    all_ones = (1 << length) - 1
    spaces = {frozenset((0, all_ones))}
    even = [x for x in range(1, all_ones) if not parity(x)]
    for _ in range(j-1):
        nxt = set()
        for space in spaces:
            for x in even:
                if x not in space and all(not parity(x & y) for y in space):
                    nxt.add(space | frozenset(x ^ y for y in space))
        spaces = nxt
    for space in spaces:
        assert len(space) == 1 << j
        for info in combinations(range(length), j):
            mask = sum(1 << i for i in info)
            if len({x & mask for x in space}) == 1 << j:
                assert len({x & (mask ^ all_ones) for x in space}) == 1 << j
                break
        else:
            raise AssertionError("missing information set")
    return len(spaces)


def phases(n):
    monomials = [1 << i for i in range(n)]
    monomials += [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
    cols = [sum((x & m == m) << j for j, m in enumerate(monomials))
            for x in range(1 << n)]
    return [[(-1 if parity(s & col) else 1) for col in cols]
            for s in range(1 << len(monomials))]


def check_moments():
    for j in range(1, 5):
        assert code_count(j) == prod(2**i+1 for i in range(1, j))
    n = 4
    signs = phases(n)
    d = 1 << n
    for v in ([1]*d, [(-1)**x * (1+(x*x % 13)) for x in range(d)]):
        norm2 = sum(x*x for x in v)
        for y in [0, 1, 7, 15]:
            values = [sum(h*v[x]*(-1)**parity(y & x) for x, h in enumerate(s))
                      for s in signs]
            for j in range(1, 9):
                assert sum(x**(2*j) for x in values) <= (
                    len(signs)*prod(2**i+1 for i in range(1, j))*norm2**j
                )
    print("exact self-dual code counts/complement information sets; quadratic moments through order 16")


def check_gate_and_conditional():
    c, d = F(4, 5), F(3, 5)
    signs = phases(2)
    for v0 in [F(3, 5), F(-3, 5)]:
        p = (1-v0)/2
        v = [v0, F(0), F(4, 5), F(0)]
        for scale in [64, 128, 256]:
            t = F(1, scale)
            alpha, beta = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            masses = [F(0), F(0)]
            h, out, reference_mass, eta2, eta4 = (F(0) for _ in range(5))
            for s, x, flag in product(signs, range(4), [1, -1]):
                w = sum(s[y]*(-1)**parity(x & y)*v[y] for y in range(4))/2
                # Amplitudes scaled by sqrt(number of seeds), common to both branches.
                a, y = (alpha+flag*beta)/4, alpha/4+flag*beta*w/2
                assert a > 0 and y > 0 and c*a-d*y > 0 and d*a+c*y > 0
                norm = a*a + y*y
                eta = (a*a-y*y)/norm
                ref = 2*a*a
                masses[0] += a*a
                masses[1] += y*y
                h += a*y
                out += (d*a+c*y)**2
                reference_mass += ref
                eta2 += ref*eta**2
                eta4 += ref*eta**4
                assert 2*(a*y)**2 == (1-eta**2)*norm**2/2
            K = len(signs)
            assert [m/K for m in masses] == [F(1, 2)]*2
            assert h/K == F(1, 2)-beta*beta*p
            assert out/K == F(1, 2)+c*d*(1-2*beta*beta*p)
            assert reference_mass/K == 1
            assert abs(eta2/(4*K*beta*beta)-p) <= 20*beta
            assert eta4/K <= 100*beta**4
    for a, v in product(range(-6, 7), repeat=2):
        assert (max(0, a)-v)**2 <= (a-v)**2+min(0, v)**2
    # At k >= 1000 / b**4, threshold separation cd*b**2/4 gives >2
    # in the Hoeffding exponent; e**2 > 6 follows from its series.
    assert 2000*(c*d/4)**2 > 2
    print("exact diagonal, cross, readout, conditional and clipping checks for both answer regimes")


if __name__ == "__main__":
    check_moments()
    check_gate_and_conditional()
