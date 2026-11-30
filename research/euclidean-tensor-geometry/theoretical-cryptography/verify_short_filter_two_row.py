#!/usr/bin/env python3
"""Exact finite check of the random-ratio image and short-filter count.

The finite parameter is not in the asymptotic high-noise regime.  This checks
the linear-algebra part of the two-row theorem, not Ring-LWE security.
"""

from collections import Counter
from itertools import product as cartesian_product

from verify_short_subfactor_filter import product, short_filter


def centered(x, q):
    x %= q
    return x if x <= q // 2 else x - q


def transpose_action(c, v, q):
    n = len(v)
    out = []
    for j in range(n):
        basis = [0] * n
        basis[j] = 1
        cv = product(c, basis, q, q - 1)
        out.append(centered(sum(v[k] * cv[k] for k in range(n)), q))
    return tuple(out)


def main():
    n, q, h, threshold = 4, 17, 2, 5
    r = n // h
    _, eta, g, _ = short_filter(q, n, h)
    v = [0] * n
    for k, x in enumerate(g):
        v[k * r] = x

    image_counts = Counter(transpose_action(c, v, q)
                           for c in cartesian_product(range(q), repeat=n))
    assert len(image_counts) == q ** r
    assert set(image_counts.values()) == {q ** (n - r)}
    fixed_hits = sum(sum(x * x for x in w) <= threshold * threshold
                     for w in image_counts)
    fixed_probability = fixed_hits / len(image_counts)
    cube_bound = ((2 * threshold + 1) / q) ** r
    assert fixed_probability <= cube_bound

    short_filters = []
    for pair in cartesian_product(range(-threshold, threshold + 1), repeat=h):
        if sum(x * x for x in pair) > threshold * threshold:
            continue
        if pair == (0,) * h:
            continue
        if all(pair[k] % q == pair[0] * pow(eta, k, q) % q
               for k in range(h)):
            short_filters.append(pair)
    assert len(short_filters) > 0
    assert all(any(x % q for x in pair) for pair in short_filters)

    print({"N": n, "q": q, "h": h, "r": r,
           "image_size": len(image_counts),
           "image_fiber_size": q ** (n - r),
           "short_filters": len(short_filters),
           "fixed_short_probability": fixed_probability,
           "coefficient_cube_bound": cube_bound})


if __name__ == "__main__":
    main()
