#!/usr/bin/env python3
"""Integer minimum receipt counts for the T=0 D0 deck."""
from itertools import product

keys = ((0,6,6),(1,4,2),(2,3,0),(2,2,2),(2,2,0),(3,3,0),
        (3,1,0),(4,1,0),(4,0,0),(5,0,0),(6,0,0))
old = (12,8,5,4,6,3,2,0,0,0,0)
sets = [{i for i in range(3) if (mask >> i) & 1} for mask in range(8)]
minimum = {}
for U, V in product(sets, repeat=2):
    p = u = price = 0
    for i in range(3):
        A, B = U - {i}, V - {i}
        a2, b2 = len(A) == 2, len(B) == 2
        p += int(a2) + int(b2)
        u += 2 * int(a2 and b2)
        crossed = [(a,b) for a in A for b in B if a != b]
        if crossed:
            assert len({(0,a) for a,b in crossed} | {(1,b) for a,b in crossed}) == 2 * len(crossed)
            price += 2 * len(crossed) + int(a2) + int(b2)
        elif (len(U) == 3 or len(V) == 3) and a2 != b2:
            price += 1
    key = (6 - len(U) - len(V), p, u)
    minimum[key] = min(price, minimum.get(key, price))
assert set(minimum) == set(keys)
prices = tuple(minimum[k] for k in keys)
assert prices == (18,12,7,6,8,3,3,0,0,0,0)
assert tuple(a-b for a,b in zip(prices,old)) == (6,4,2,2,2,0,1,0,0,0,0)
print("PASS: all 64 masks; 11 minima:", prices)
