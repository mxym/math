#!/usr/bin/env python3
"""Exact finite checks for FactorPhaseMultiplicityMagicThresholds.md."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Run this exact checker without -O.")


def add(a, b):
    out = defaultdict(lambda: (F(0), F(0)), a)
    for j, (x, y) in b.items():
        u, v = out[j]
        out[j] = (u + x, v + y)
    return {j: w for j, w in out.items() if any(w)}


def times(a, b):
    out = defaultdict(lambda: (F(0), F(0)))
    for j, (x, y) in a.items():
        for k, (u, v) in b.items():
            r, s = out[j + k]
            out[j + k] = (r + x * u - y * v, s + x * v + y * u)
    return {j: w for j, w in out.items() if any(w)}


def mean(a):
    x, y = a.get(0, (F(0), F(0)))
    assert y == 0
    return x


def scale(a, q):
    return {j: (x * q, y * q) for j, (x, y) in a.items()}


def four_copy():
    one = {0: (F(1), F(0))}
    cos = {1: (F(1, 2), F(0)), -1: (F(1, 2), F(0))}
    sin = {1: (F(0), F(-1, 2)), -1: (F(0), F(1, 2))}
    wx = scale(add(one, cos), F(1, 2))
    wy = scale(add(one, sin), F(1, 2))
    w = times(times(wx, wx), wy)
    p = mean(w)
    rx, ry = mean(times(w, cos)) / p, mean(times(w, sin)) / p
    assert (p, rx, ry) == (F(3, 16), F(2, 3), F(5, 12))
    assert rx + ry == F(13, 12) > 1
    assert rx * rx + ry * ry == F(89, 144) < 1
    print("mixed", p, rx, ry)


def six_copy():
    # Actual 64 basis words; explicitly apply both Pauli projectors.
    n = 6
    mask = (1 << n) - 1
    vec = [
        {q.bit_count(): (F(1, 8), F(0))}
        if q.bit_count() % 2
        else {}
        for q in range(mask + 1)
    ]
    joint = [
        scale(add(vec[q], scale(vec[q ^ mask], -1)), F(1, 2))
        for q in range(mask + 1)
    ]
    nonzero = [q for q, amp in enumerate(joint) if amp]
    assert sorted(q.bit_count() for q in nonzero) == [1] * 6 + [5] * 6
    # Qubits 4,5,6 are |0>; |+> pair on 2,3 supplies factor 1/2.
    res = [{}, {}]
    for q, amp in enumerate(joint):
        if q >> 3 == 0:
            res[q & 1] = add(res[q & 1], scale(amp, F(1, 2)))
    a = {1: (F(1, 32), F(0)), 5: (F(-1, 32), F(0))}
    assert res == [scale(a, 2), a]
    means = [
        sum(x * x + y * y for x, y in v.values())
        for v in res
    ]
    assert sum(means) == F(5, 512)
    print("pure", sum(means), "amplitude ratio 2:1")


def grid_and_extremes():
    roots = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for exponent in range(-12, 13):
        x = sum(roots[(k * exponent) % 4][0] for k in range(4))
        y = sum(roots[(k * exponent) % 4][1] for k in range(4))
        assert (x, y) == (4 * (exponent % 4 == 0), 0)
    cap_count = form_count = 0
    for n in range(1, 8):
        # Every cap within a nonzero minimal grid restriction is 4 or 5.
        for caps in product((4, 5), repeat=n):
            cap_count += 1
            terms = list(product(*(range(c - 3) for c in caps)))
            coeffs = defaultdict(int)
            for k, b in enumerate(terms, 1):
                for h in product((0, 1), repeat=n):
                    a = tuple(bi + 4 * hi for bi, hi in zip(b, h))
                    coeffs[a] += k * (-1) ** (n - sum(h))
            assert len(coeffs) == (1 << n) * len(terms)
            for k, b in enumerate(terms, 1):
                a = tuple(5 * bi for bi in b)
                assert all(ai in (0, ci) for ai, ci in zip(a, caps))
                assert coeffs[a] == k * (-1) ** (n - sum(b))
                form_count += 1
    assert cap_count == 254 and form_count == 3279
    print("extremes", cap_count, form_count)


if __name__ == "__main__":
    four_copy()
    six_copy()
    grid_and_extremes()
    print("PASS")
