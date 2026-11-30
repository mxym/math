"""Exact finite checks for root partitions and output periods; no input interface."""

from itertools import product
from math import comb
import random


def clean(p):
    q = list(p)
    while len(q) > 1 and not q[-1]:
        q.pop()
    return q


def val(p, x):
    y = 0
    for a in reversed(p):
        y = y * x + a
    return y


def mul(p, q):
    z = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            z[i + j] += x * y
    return clean(z)


def shift_scale(p, a, d, q):
    return clean([(d ** i * sum(p[j] * comb(j, i) * a ** (j - i)
                                 for j in range(i, len(p)))) % q
                  for i in range(len(p))])


def v2(n):
    return (n & -n).bit_length() - 1 if n else 10**9


def cylinders(poly, k):
    q = 1 << k
    todo = [(0, 0, [c % q for c in poly])]
    answer = []
    seen = 0
    while todo:
        a, ell, g = todo.pop()
        seen += 1
        if not any(g):
            answer.append((a, ell))
            continue
        z = min(v2(c) for c in g)
        rem = clean([(c >> z) % 2 for c in g])
        for b in (0, 1):
            if val(rem, b) % 2:
                continue
            assert ell < k
            t = shift_scale(rem, b, 1, 2)
            m = next(i for i, c in enumerate(t) if c)
            assert m >= 1
            child = shift_scale(g, b, 2, q)
            if any(child):
                zz = min(v2(c) for c in child)
                assert len(clean([(c >> zz) % 2 for c in child])) - 1 <= m
            todo.append((a + ((1 << ell) * b), ell + 1, child))
    assert seen <= (k + 1) * max(1, len(clean(poly)) - 1)
    assert len(answer) <= max(1, len(clean(poly)) - 1)
    return sorted(answer)


def period(polys, a, ell, k):
    q = 1 << k
    for j in range(k - ell + 1):
        if all((val(p, a + ((u + (1 << j)) << ell)) - val(p, a + (u << ell))) % q == 0
               for p in polys for u in range(len(p))):
            return j
    raise AssertionError("finite quotient must have a period")


def root_controls():
    rng = random.Random(20261130)
    names = []
    for d in range(0, 6):
        names.extend([rng.randrange(-8, 9) for _ in range(d + 1)] for _ in range(52))
    names += [[0], [0, 0, 1], [0, 1, 1], [0, 0, 0, 0, 1]]
    rows = cells = 0
    for p, k in product(names, range(1, 9)):
        cs = cylinders(p, k)
        by_certificate = [x for a, ell in cs for x in range(a, 1 << k, 1 << ell)]
        assert len(set(by_certificate)) == len(by_certificate)
        assert sorted(by_certificate) == [x for x in range(1 << k) if val(p, x) % (1 << k) == 0]
        rows += 1
        cells += len(cs)
    return rows, cells


def profile_controls():
    rng = random.Random(42)
    checks = 0
    for _ in range(700):
        k = rng.randrange(2, 11)
        ell = rng.randrange(k + 1)
        a = rng.randrange(1 << ell)
        polys = [[rng.randrange(-15, 17) for _ in range(rng.randrange(1, 6))]
                 for _ in range(3)]
        out = [tuple(val(p, a + (u << ell)) % (1 << k) for p in polys)
               for u in range(1 << (k - ell))]
        expect = next(j for j in range(k - ell + 1)
                      if all(x == out[(u + (1 << j)) % len(out)]
                             for u, x in enumerate(out)))
        assert period(polys, a, ell, k) == expect
        checks += 1
    return checks


def fixture_controls():
    stable_pair = [[3, -51, 0, 1], [5, -102, 0, 2]]
    cancellation_pair = [[1, 6], [3, -10]]
    witness_rows = 0
    for k in range(7, 14):
        q = 1 << k
        a = next(t for t in range(q) if (t * t - 17) % q == 0)
        for fixture, t in ((0, a), (1, pow(15, -1, q))):
            polys = stable_pair if fixture == 0 else cancellation_pair
            x, y = [val(p, t) % q for p in polys]
            if min(x, y) < 3:
                continue
            N = x * y
            poly = mul(*polys)
            poly[0] -= N
            got = [(r, ell) for r, ell in cylinders(poly, k)
                   if (t - r) % (1 << ell) == 0]
            assert len(got) == 1
            r, ell = got[0]
            assert (ell, period(polys, r, ell, k)) == (
                ((k + 1) // 2, 0) if fixture == 0 else ((k - 1) // 2, k // 2))
            assert ell + v2(val([j * poly[j] for j in range(1, len(poly))], t)) >= k
            assert x * y == N and min(x, y) > 1 and max(x, y) < N
            witness_rows += 1
    assert witness_rows >= 10
    return witness_rows


def sublevel_controls():
    rng = random.Random(17)
    checks = 0
    for d in range(1, 6):
        for _ in range(40):
            p = [rng.randrange(-15, 20) for _ in range(d + 1)]
            if not any(c % 2 for c in p):
                p[0] |= 1
            for j in range(1, 8):
                w = d * (j - 1) + 1
                count = len({t % (1 << j) for t in range(256)
                             if val(p, t) % (1 << w) == 0})
                assert count <= d
                checks += 1
    return checks


if __name__ == "__main__":
    print("PASS root partitions / terminal cells:", *root_controls())
    print("PASS exact common output periods:", profile_controls())
    print("PASS fixed algebraic cylinder fixtures:", fixture_controls())
    print("PASS primitive sublevel occupancy:", sublevel_controls())
