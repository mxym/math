#!/usr/bin/env python3
"""Exact cyclic-cocycle counts and dimension/parity budgets."""

from functools import lru_cache
from math import gcd, prod


cyclic = checks = 0
for m in range(2,90):
    for n in range(1,19):
        for u in range(m):
            if gcd(u,m)!=1 or pow(u,n,m)!=1:
                continue
            N = sum(pow(u,j,m) for j in range(n)) % m
            ker = {x for x in range(m) if N*x%m==0}
            cob = {(u-1)*x%m for x in range(m)}
            assert cob <= ker
            # Check the exact cyclic quotient, not only its inequality.
            reps={min((x+v)%m for v in cob) for x in ker}
            assert len(reps)*len(cob)==len(ker)
            assert n%len(reps)==0 and all(n*x%m in cob for x in reps)
            checks += len(reps)
            cyclic += 1
print(f"cyclic norm/coboundary tables {cyclic}; explicit cohomology classes {checks}")


@lru_cache(maxsize=None)
def phi(n):
    return sum(gcd(i,n)==1 for i in range(1,n+1))


@lru_cache(maxsize=None)
def mic(d):
    return max(m for m in range(2,2*d*d+1,2) if d%phi(m)==0)


@lru_cache(maxsize=None)
def scaled_rad(d):
    return d*mic(d)//2


def partitions(n,l=1):
    if n==0:
        yield ()
    for p in range(l,n+1):
        yield from ((p,)+xs for xs in partitions(n-p,p))


budgets = equal = failmulti = 0
for d in range(1,25):
    for xs in partitions(d):
        # Independent minimize over all choices of projection field and use the
        # exact maximal allowable root-of-unity degree, not a floor estimate.
        score = min(scaled_rad(x)*prod(mic(y) for j,y in enumerate(xs) if i!=j)
                    for i,x in enumerate(xs))
        assert score <= 6**(d//2)
        if score == 6**(d//2):
            assert set(xs) <= {1,2} and xs.count(1)==d%2
            equal += 1
        if sum(x%2 for x in xs)>=2:
            assert score < 6**(d//2)
            failmulti += 1
        budgets += 1
print(f"complete single-block degree partitions {budgets}; equal-bound cases {equal}; strict multiple-odd cases {failmulti}")
