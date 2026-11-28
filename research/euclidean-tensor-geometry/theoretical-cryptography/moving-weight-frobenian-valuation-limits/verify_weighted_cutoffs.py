#!/usr/bin/env python3
"""Independent exact finite-height checks for two- and three-ray models."""
from itertools import product
from math import gcd, isqrt

def count_direct(B, w, c):  # optional exact sublevel condition on each coordinate
    A = [1]*len(w)
    tabs = [[1]]*len(w)
    for i, e in enumerate(w):
        tab = [1]
        j = 2
        while j**e <= B and (not c[i] or j <= c[i]):
            tab.append(j**e)
            j += 1
        tabs[i] = tab
    cnt = 0
    def walk(i, prod):
        nonlocal cnt
        if i == len(w):
            cnt += 1
            return
        for a, p in enumerate(tabs[i], 1):
            if p*prod > B:
                break
            if all(gcd(a, A[j]) == 1 for j in range(i)):
                A[i] = a
                walk(i+1, p*prod)
    walk(0, 1)
    return cnt

def prime_list(n):
    return [j for j in range(2, n+1) if all(j % d for d in range(2, isqrt(j)+1))]

def count_euler(B, w, c):
    ell = len(w)
    prod = {(1,)*ell:1}
    N = max(1, min(B, 2))
    while (N+1)**min(w) <= B:
        N += 1
    for p in prime_list(N):
        one = (1,)*ell
        local = [(one, 1)]
        for i, j in enumerate(w):
            t = p
            while t**j <= B and (not c[i] or t <= c[i]):
                loc = tuple(t if a == i else 1 for a in range(ell))
                local.append((loc, t**j))
                t *= p
        nxt = {}
        for a, h in prod.items():
            for b, p0 in local:
                if h*p0 > B:
                    continue
                e = tuple(x*y for x,y in zip(a,b))
                if all(not k or e[i] <= k for i,k in enumerate(c)):
                    assert e not in nxt   # unique p-adic expansion
                    nxt[e] = h*p0
        prod = nxt
    return len(prod)

panel = total = tests = 0
for D in (5, 6, 7):
    for w in ((3,3), (3,4), (3,5), (4,4,4), (4,5,6), (5,5,7)):
        B = 2**(D*min(w))
        n = len(w)
        for c in [(0,)*n]+[tuple(1+i if j==k else 0 for j in range(n))
                                for k,i in product(range(n), (1,2,4))]:
            a = count_direct(B,w,c)
            b = count_euler(B,w,c)
            assert a == b, (D,w,c,a,b)
            total += a
            tests += 1
        panel += 1
print(f"integer weighted-cutoff panels={panel}; angle sublevel and full checks={tests}; count sum={total}")
print("pairwise coprimality enumeration agrees with unmarked prime support expansion")
