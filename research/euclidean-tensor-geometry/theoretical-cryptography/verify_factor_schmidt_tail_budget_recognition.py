#!/usr/bin/env python3
"""Exact finite checks for FactorSchmidtTailBudgetRecognition.md."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def flag_angle(m):
    return Q(m*m-1, m*m+1), Q(2*m, m*m+1)


def rotate(v, target, c, s, ctrl=None):
    u = defaultdict(Q)
    for x, a in v.items():
        if ctrl is not None and not ((x >> ctrl) & 1):
            u[x] += a
            continue
        bit = (x >> target) & 1
        u[x] += c*a
        u[x ^ (1 << target)] += s*a*(1-2*bit)
    return {x: a for x, a in u.items() if a}


def bit_flip(v, target, controls):
    mask = sum(1 << k for k in controls)
    return {x ^ ((1 << target) if x & mask == mask else 0): a
            for x, a in v.items()}


def reduced(v, mask):
    columns = defaultdict(dict)
    for x, a in v.items():
        columns[x & ~mask][x & mask] = a
    gram = defaultdict(Q)
    for col in columns.values():
        for x, a in col.items():
            for y, b in col.items():
                gram[x, y] += a*b
    return {xy: a for xy, a in gram.items() if a}


def dist_checks():
    # F=0, work=1,2, copied leaf=3, pendant leaves start at 4.
    endpoints = 0
    covers = 0
    for m, n, j, K in product((2, 3, 7, 53),
                              (2, 3, 5, 17),
                              (1, 3, 4),
                              (1, 2, 4, 6)):
        c, s = flag_angle(m)
        a, b = flag_angle(n)
        d, e = flag_angle(j)
        # Prefixes of a flag-controlled work circuit, including an
        # entangling controlled-CNOT and an unconditional final copy.
        stages = [{0: c, 1: s}]
        stages += [rotate(stages[-1], 1, a, b, ctrl=0)]
        stages += [bit_flip(stages[-1], 2, (0, 1))]
        stages += [rotate(stages[-1], 1, d, e, ctrl=0)]
        stages += [bit_flip(stages[-1], 2, (0,))]
        stages += [bit_flip(stages[-1], 3, (1,))]
        p0 = sum(v*v for x, v in stages[-2].items() if x & 2)
        assert 0 <= p0 <= s*s
        z = min(p0, 1-p0)
        assert s*s < Q(1, 2) or m == 2
        # The theorem picks m large; include some small toy cases but
        # only the range s^2<1/2 is used in the proof.
        for t, state in enumerate(stages):
            assert state[0] == c and sum(v*v for v in state.values()) == 1
            assert all(x == 0 or x & 1 for x in state)
            for k in range(K):
                mask = (1 << 3) | sum(1 << (i+4) for i in range(k))
                rho = reduced(state, mask)
                target = {(0, 0): 1-p0, (8, 8): p0} if t+1 == len(stages) else {(0, 0): 1}
                assert rho == {xy: v for xy, v in target.items() if v}
                if t+1 == len(stages):
                    assert z == min(rho.get((0, 0), 0), rho.get((8, 8), 0))
                covers += 1
            for i in range(K-1):
                assert reduced(state, 1 << (i+4)) == {(0, 0): 1}
        if s*s < Q(1, 2):
            assert z == p0
        endpoints += 1
    return endpoints, covers


def floor_ceil(x):
    return -(-x.numerator // x.denominator)


def bounds_checks():
    tested = 0
    for (a, b, B), R in product((
        (Q(1,2500), Q(3,5000), Q(1,900)),
        (Q(1,100), Q(1,4), Q(7,25)),
        (Q(1,100001), Q(1,100000), Q(1,99000)),
        (Q(1,4)-Q(1,10**7), Q(1,4), Q(1,4)+Q(1,10**6)),
    ), (0, 1, 5, 13, 29, 1000, 100000)):
        C = (b+B)/2
        d = min(a, C-b, B-C, 1)
        delta = d/(8*(C+1))
        m = max(2, floor_ceil(8*(R+1)/d))
        cos, sin = flag_angle(m)
        assert cos*cos + sin*sin == 1
        w = sin*sin
        K = floor_ceil(C/w)
        assert 0 < w < Q(1,2)
        assert 0 <= (R+1)*w <= d/8
        assert C <= K*w < C+w
        assert K*w*delta + R*w < a
        assert K*w*(1-delta) > b
        assert K*w + R*w < B
        tested += 1
    return tested


def partitions(n, cap):
    if n == 0:
        yield ()
    else:
        for k in range(min(n, cap), 0, -1):
            for suffix in partitions(n-k, k):
                yield (k,)+suffix


def moment_checks():
    cases = 0
    assert Q(3,4)**2-Q(1,256) > Q(35,64)
    assert Q(35,64)-Q(1,256) > Q(17,32)
    for top in range(17, 33):
        for rest in partitions(32-top, top):
            lam = Q(top,32)
            for k in (1, 2, 5, 9):
                mu = sum(Q(x,32)**k for x in (top,)+rest)
                assert lam**k <= mu <= lam**k+(1-lam)**k
                assert mu <= (lam+Q(15,17)**k)**k
                cases += 1
    return cases


if __name__ == "__main__":
    print("EXACT endpoint/checkpoint-path cases", *dist_checks())
    print("EXACT endpoint-budget parameter sets", bounds_checks())
    print("EXACT moment spectra/orders", moment_checks())
    print("PASS")
