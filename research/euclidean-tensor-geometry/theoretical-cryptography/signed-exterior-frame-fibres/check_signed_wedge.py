#!/usr/bin/env python3
"""Exact signed wedge enumeration versus the rational determinant-one fibre."""
from collections import Counter
from functools import reduce
from itertools import combinations, product
from math import gcd


def det(c):
    if len(c) == 2:
        (a, b), (c, d) = c
        return a*d - b*c
    (a, b, c), (d, e, f), (g, h, i) = c
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def minor(frame, rows):
    return det(tuple(tuple(v[i] for i in rows) for v in frame))


def wedge(frame, slots):
    return tuple(minor(frame, rows) for rows in slots)


def verify(d, r, side):
    alphabet = tuple(product(range(-side, side+1), repeat=d))
    slots = tuple(combinations(range(d), r))
    direct, first, by_plane, grouped = Counter(), {}, Counter(), Counter()
    nonprimitive, full = 0, 0
    for x in product(alphabet, repeat=r):
        w = wedge(x, slots)
        if not any(w):
            continue
        direct[w] += 1
        first.setdefault(w, x)
        g = reduce(gcd, w)
        unit = tuple(c//g for c in w)
        sign = 1 if next(c for c in unit if c) > 0 else -1
        h = tuple(sign*c for c in unit)
        by_plane[h] += 1
        grouped[h, g, sign] += 1
        nonprimitive += g > 1
        full += 1

    signed = Counter()
    for (h, g, sign), count in grouped.items():
        assert count == direct[tuple(sign*g*c for c in h)]
        assert count == grouped[h, g, -sign]
        signed[h] += count
    assert signed == by_plane
    for q in (0, 1, 2):
        assert sum(c**(q+1) for c in direct.values()) == 2*sum(
            c**(q+1) for (_, _, sign), c in grouped.items() if sign == 1
        )
    # Each frame with the same determinant belongs to a possibly distinct
    # sublattice. Keep all finitely many rational columns and impose det=1,
    # rather than keeping only integer coefficient matrices.
    order = sorted(direct, key=lambda w: (reduce(gcd, w), w))
    indices = sorted({i*(len(order)-1)//29 for i in range(30)})
    check_pairs = 0
    genuinely_rational = 0
    for j in indices:
        w = order[j]
        x = first[w]
        pivot = next(i for i, z in enumerate(w) if z)
        D = w[pivot]
        rows = slots[pivot]
        coeff = []
        for v in alphabet:
            a = tuple(minor(x[:i] + (v,) + x[i+1:], rows) for i in range(r))
            if all(sum(x[i][j]*a[i] for i in range(r)) == D*v[j]
                   for j in range(d)):
                coeff.append(a)
        keep = 0
        for a in product(coeff, repeat=r):
            check_pairs += 1
            if det(a) == D**r:
                keep += 1
                genuinely_rational += any(z % D for col in a for z in col)
        assert keep == direct[w]

    assert sum(direct.values()) == full and nonprimitive > 0
    return full, len(direct), len(by_plane), len(indices), check_pairs, genuinely_rational


panels = [verify(3, 2, 1), verify(3, 2, 2), verify(4, 3, 1)]
assert sum(p[-1] for p in panels) > 0
print("panels / frames / signed wedges / planes / sampled fibres / rational candidates / nonintegral matches:",
      len(panels), *(sum(row[j] for row in panels) for j in range(len(panels[0]))))
