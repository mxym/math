#!/usr/bin/env python3
from itertools import combinations
from collections import Counter

M = (53,77,83,106,154,166,169,212)
pairs = list(combinations(range(8),2))
def edges(P,Q):
    return sum((M[x]>>y)&1 for x in P for y in Q)
hist = Counter()
for A,B in combinations(pairs,2): # A<B, simultaneous negation of w
    if set(A)&set(B): continue
    for C in pairs:
        if edges(A,C): continue
        for D in pairs:
            if set(C)&set(D) or edges(B,D): continue
            hist[tuple(sorted((edges(A,D),edges(B,C))))] += 1
assert hist == {(2,2):6,(2,3):16,(2,4):12,(3,3):52,(3,4):8}
print(sum(hist.values()),sorted(hist.items()),"PASS: no 4,4")
