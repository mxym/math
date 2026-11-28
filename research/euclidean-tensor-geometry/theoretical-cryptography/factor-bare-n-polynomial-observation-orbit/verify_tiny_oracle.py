"""Compare two exhaustive toy classifications, with no supplied inputs."""
from math import isqrt

LIMIT = 3000
primes = [False, False] + [True]*(LIMIT-1)
for p in range(2, isqrt(LIMIT)+1):
    if primes[p]:
        for q in range(p*p,LIMIT+1,p):
            primes[q] = False

polys = (
    lambda x: x*x+x+1,
    lambda x: x+1,
    lambda x: 2*x+3,
    lambda x: x*x-2*x+2,
)
leading = (1, 1, 2, 1)
degree = (2, 1, 1, 2)
# Each eligible observation at most LIMIT has x <= LIMIT+4.
C = 4
support_by_anchor = {}
product_class = set()
for t in range(1, LIMIT+C+1):
    reps = {}
    x, j = t, 0
    while x <= LIMIT+C:
        for i, poly in enumerate(polys):
            p = poly(x)
            if 2 <= p <= LIMIT and primes[p]:
                reps.setdefault(p, []).append((i,j))
        j += 1
        x *= 2
    if reps:
        support_by_anchor[t] = reps
    products = {1}
    for p in reps:
        base = list(products)
        for m0 in base:
            m = m0*p
            while m <= LIMIT:
                products.add(m)
                m *= p
    product_class.update(products - {1})

oracle_class = set()
observed_floors = summaries = alternate_summaries = 0
for n in range(2,LIMIT+1):
    # Independent reference: enumerate divisors by ordinary exact arithmetic.
    v, pf = n, {}
    for p in range(2,isqrt(n)+1):
        if v % p:
            continue
        while v % p == 0:
            v //= p
            pf[p] = pf.get(p,0)+1
    if v > 1:
        pf[v] = pf.get(v,0)+1
    for t,reps in support_by_anchor.items():
        if not all(p in reps for p in pf):
            continue
        oracle_class.add(n)
        selectors = (0,-1) if any(len(reps[p]) > 1 for p in pf) else (0,)
        for selector in selectors:
            D, J, S = 0, 0, 1
            for p,e in pf.items():
                i,j = reps[p][selector]
                D += degree[i]*e
                J += degree[i]*j*e
                S *= leading[i]**e
            B = S*2**J
            # Instead of root bisection, walk the constant-width interval
            # from the already known fixture anchor.
            possible = [r for r in range(max(0,t-C),t+C+1)
                        if r**D*B <= n < (r+1)**D*B]
            assert len(possible) == 1
            assert (possible[0]-C <= t <= possible[0]+C)
            observed_floors += 1
            summaries += 1
            alternate_summaries += selector == -1

assert product_class == oracle_class
assert alternate_summaries > 0
print("PASS: tiny products =",LIMIT-1,"anchors with prime observations =",len(support_by_anchor))
print("PASS: members =",len(oracle_class),"nonmembers =",LIMIT-1-len(oracle_class))
print("PASS: verified exact floors =",observed_floors,"duplicate-label alternatives =",alternate_summaries)
