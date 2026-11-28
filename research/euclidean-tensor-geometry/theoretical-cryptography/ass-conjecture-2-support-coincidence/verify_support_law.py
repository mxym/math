"""Exhaustive coefficient-space check for fixed finite toy rings only."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

TOYS = ((3, 5, 2), (5, 7, 3), (5, 7, 4))

def multiply(a, b, p):
    r = len(a)
    return tuple(sum(a[j] * b[(i - j) % r] for j in range(r)) % p
                 for i in range(r))

def histogram(p, q, r):
    assert gcd(p, r) == 1
    images = set()
    masks = Counter()
    for a in product(range(p), repeat=r):
        image = (1,) + (0,) * (r - 1)
        substituted = tuple(a[(pow(p, -1, r) * i) % r] for i in range(r))
        for _ in range(q):
            image = multiply(image, substituted, p)
        images.add(image)
        masks[tuple(c != 0 for c in image)] += 1
    assert len(images) == p**r
    assert len(masks) == 2**r
    assert all(count == (p - 1)**sum(mask) for mask, count in masks.items())
    return masks

for p, q, r in TOYS:
    left, right = histogram(p, q, r), histogram(q, p, r)
    same = Fraction(sum(n * right[s] for s, n in left.items()), (p * q)**r)
    assert same == Fraction((p - 1)*(q - 1) + 1, p*q)**r
    print(f"p={p}, q={q}, r={r}: {p**r}+{q**r} vectors, equality={same}")
