#!/usr/bin/env python3
"""Direct coefficient-box enumeration and exact feasibility for small fibres."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor


def rem(c, q):
    d = len(q)-1
    v = list(map(F, c)) + [F(0)]*max(0, d-len(c))
    for k in range(len(v)-1, d-1, -1):
        a = v[k]/q[-1]
        for i in range(d+1):
            v[k-d+i] -= a*q[i]
    return tuple(v[:d])


def solve(cols, b):
    """Unique solution for independent columns only, including the empty set."""
    k = len(cols)
    z = [[col[i] for col in cols]+[F(x)] for i, x in enumerate(b)]
    for j in range(k):
        pivot = next((i for i in range(j, len(z)) if z[i][j]), None)
        if pivot is None:
            return None
        z[j], z[pivot] = z[pivot], z[j]
        p = z[j][j]
        z[j] = [x/p for x in z[j]]
        for i in range(len(z)):
            if i != j:
                f = z[i][j]
                z[i] = [a-f*c for a, c in zip(z[i], z[j])]
    if any(r[-1] for r in z[k:]):
        return None
    return tuple(r[-1] for r in z[:k])


def feasible(v, box, b):
    n, d = len(box), len(b)
    movable = [j for j, (lo, hi) in enumerate(box) if lo != hi]
    for k in range(min(len(movable), d)+1):
        for free in combinations(movable, k):
            fixed = [j for j in range(n) if j not in free]
            for s in product(*(set(box[j]) for j in fixed)):
                z = [t-sum(v[j][i]*a for j, a in zip(fixed, s)) for i, t in enumerate(b)]
                u = solve([v[j] for j in free], z)
                if u is not None and all(box[j][0] <= a <= box[j][1] for j, a in zip(free, u)):
                    return True
    return False


def check_small(q, n, box):
    samples = [rem(a, q) for a in product(*(range(lo, hi+1) for lo, hi in box))]
    support = set(samples)
    v = [rem([0]*j+[1], q) for j in range(n)]
    ext = [rem(a, q) for a in product(*(set(bounds) for bounds in box))]
    cand = [range(ceil(min(z)), floor(max(z))+1) for z in zip(*ext)]
    checked = 0
    for b in product(*cand):
        assert feasible(v, box, b) == (b in support), (q, n, box, b)
        checked += 1
    return checked


boxes = points = 0
for q in [(-1, 1), (1, 1), (1, 1, 1), (-1, 0, 1), (1, 0, 1)]:
    for mask in product(range(2), repeat=4):
        # Translate some active boxes by -1 to test nonzero lower bounds.
        box = [(0, 0) if not h else ((-1, 0) if j % 2 else (0, 1)) for j, h in enumerate(mask)]
        points += check_small(q, 4, box)
        boxes += 1

bad = [
    ((-1, 2), [(0, 1), (0, 0)], (F(1, 2),), (0, 1)),
    ((-1, 0, -1, 1, 0, 1), [(0, int(j in (2, 3, 4, 8, 9))) for j in range(10)],
     (1, 0, 1, 0, 0), (1, 0, 1)),
    ((0, 0, -1, 2), [(0, 0), (0, 0), (0, 1), (0, 0)], (0, 0, F(1, 2)), (0, 0, 0, 1))]
for q, box, b, ambient_witness in bad:
    n = len(box)
    v = [rem([0]*j+[1], q) for j in range(n)]
    assert rem(ambient_witness, q) == b
    assert feasible(v, box, b)
    assert all(rem(a, q) != b for a in product(*(range(lo, hi+1) for lo, hi in box)))

for n in range(1, 9):
    q = (-2, 1)
    assert {rem(a, q)[0] for a in product(range(2), repeat=n)} == set(range(2**n))
print(f"integer boxes with all lattice candidates checked: {boxes}; points: {points}")
print(f"explicit masked holes: {len(bad)}; full binary alphabet distinction: 8 lengths")
