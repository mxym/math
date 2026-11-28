"""Exact finite-inequality checks for lists of tiny progressions."""
from fractions import Fraction
from itertools import combinations
from math import isqrt
from random import Random

primes = (5,7,11,13)
u = 4
v = len(primes)
s = isqrt(v)+1
sets = [
    [(35,2,6),(55,4,6),(65,4,6),(77,4,6),(91,-3,6),(143,1,1)],
    [(35,5,2),(55,0,9),(35,7,2),(55,3,1)],
]
rng = Random(844)
for _ in range(400):
    A = []
    for j in range(rng.randrange(1,8)):
        c = rng.randrange(-14,15)
        L = rng.randrange(1,16)
        A.append((rng.randrange(1,260)+L*abs(c),c,L))
    sets.append(A)

seen_cross_overlap = 0
seen_bad_steps = 0
for testno,A in enumerate(sets):
    H = max(b+i*c for b,c,L in A for i in range(L))
    m = 0
    while u**(m+1) <= H:
        m += 1
    covered = set()
    qualified = set()
    exceptional = set()
    all_blocks = []
    Ltot = 0
    for b,c,L in A:
        if c == 0:
            L = 1
        Ltot += L
        assert L-1 < u*u
        bad = {p for p in primes if L>1 and c%p == 0}
        assert len(bad) <= m
        seen_bad_steps += len(bad)
        line = []
        for i in range(L):
            val = b+i*c
            assert val > 0
            B = {p for p in primes if val%p == 0}
            assert len(B) <= m
            good = B-bad
            line.append(good)
            for p in B:
                for q in B-{p}:
                    covered.add((p,q))
                    (qualified if p in good and q in good else exceptional).add((p,q))
        assert all(len(x & y) <= 1 for x,y in combinations(line,2))
        assert all(sum(p in x for x in line) <= 1+Fraction(L,u) for p in primes)
        if any(len(x & y) > 1 for x in line for y in all_blocks):
            seen_cross_overlap += 1
        all_blocks.extend(line)
    if testno == 0:
        assert len(covered) == v*(v-1)
        assert all(sum(any((b+i*c)%(p*q) == 0 for i in range(L))
                       for p,q in combinations(primes,2)) < v*(v-1)//2
                   for b,c,L in A)
    k = len(A)
    assert covered == qualified | exceptional
    assert len(exceptional) <= 2*k*m*v
    assert len(covered) <= s*v*(k+Fraction(Ltot,u)) + k*m*v*(2+Fraction(s*s,s*s-v))
assert len(sets) == 402 and seen_cross_overlap and seen_bad_steps
print(f"PASS: {len(sets)} exact AP-list pair-cover checks; {seen_cross_overlap} cross-line repeats; {seen_bad_steps} bad-step incidences")
