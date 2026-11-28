#!/usr/bin/env python3
"""Exhaustive finite test of the integer observation claim, not factorization."""
from itertools import product

def evaluate(w, b):
    return sum(c * b**i for i, c in enumerate(w))

def reverse_carries(y, b, d, cap):
    base_digits = []
    high = y
    for _ in range(d + 1):
        high, digit = divmod(high, b)
        base_digits.append(digit)
    if high >= b:
        return None
    low = 0
    out = [0] * (d + 1)
    i, j = 0, d
    while i < j:
        # The brute reference below never uses this reconstruction formula.
        high_in = (base_digits[j] - base_digits[i] + low) % b
        w = base_digits[j] + b * high - high_in
        low_next, rem = divmod(w + low - base_digits[i], b)
        assert rem == 0
        if not (0 <= w <= cap and 0 <= low_next < b):
            return None
        out[i] = out[j] = w
        low, high = low_next, high_in
        i, j = i + 1, j - 1
    if i == j:
        w = base_digits[i] + b * high - low
        if not 0 <= w <= cap:
            return None
        out[i] = w
    elif low != high:
        return None
    if out[0] == 0 or evaluate(out, b) != y:
        return None
    return tuple(out)

vectors = queries = two_degree = 0
for b in range(2, 6):
    cap = b * (b - 1)
    by_degree = {}
    for d in range(6):
        ref = {}
        for head in product(range(cap + 1), repeat=d // 2 + 1):
            if head[0] == 0:
                continue
            mirror = head if d % 2 else head[:-1]
            w = head + mirror[::-1]
            y = evaluate(w, b)
            assert y not in ref
            ref[y] = w
            vectors += 1
        by_degree[d] = ref
        for y in range(1, max(ref) + 2):
            assert reverse_carries(y, b, d, cap) == ref.get(y)
            queries += 1
    for y in set().union(*(set(v) for v in by_degree.values())):
        hits = [d for d, v in by_degree.items() if y in v]
        length = 1
        while b**length <= y:
            length += 1
        assert all(d in {length - 2, length - 1} for d in hits)
        assert len(hits) <= 2
        two_degree += len(hits) == 2

assert reverse_carries(9, 2, 2, 2) == (1, 2, 1)
assert reverse_carries(9, 2, 3, 2) == (1, 0, 0, 1)
print(f"PASS observation: {vectors} vectors; {queries} queries; "
      f"{two_degree} two-degree values (within the tested degrees)")
