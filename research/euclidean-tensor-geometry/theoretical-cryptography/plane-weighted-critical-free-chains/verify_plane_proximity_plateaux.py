#!/usr/bin/env python3
"""Check the equality recursion on finite proximity configurations."""
import itertools
import random

rng = random.Random(8411)
cases = defects = plateaux = satellites = 0
for _ in range(240):
    n = rng.randint(3, 10)
    s = rng.randint(1, 3)
    parents = [()]
    edges = set()
    root = [0]
    for q in range(1, n):
        r = rng.randrange(10)
        if r < 2:
            P = ()
        elif r < 7 or not edges:
            P = (rng.randrange(q),)
        else:
            P = rng.choice(sorted(edges))
            edges.remove(P)
            satellites += 1
        parents.append(P)
        root.append(root[max(P)] if P else q)
        for p in P:
            edges.add((p, q))
            assert root[p] == root[q]
    b = [[0]*s for _ in range(n)]
    for p in reversed(range(n)):
        for i in range(s):
            b[p][i] = sum(b[q][i] for q in range(p+1, n) if p in parents[q])
            b[p][i] += rng.randrange(3)
    a, N = [], []
    for q, P in enumerate(parents):
        a.append(1+sum(a[p] for p in P))
        N.append([b[q][i]+sum(N[p][i] for p in P) for i in range(s)])
        assert all(b[q][i] <= b[root[q]][i] for i in range(s))
    for o in range(n):
        if parents[o] or not any(b[o]):
            continue
        eq = [q for q in range(n) if root[q] == o and b[q] == b[o]]
        for h, q in enumerate(eq, 1):
            assert parents[q] == (() if h == 1 else (eq[h-2],))
            assert a[q] == h and N[q] == [h*v for v in b[o]]
            plateaux += 1
    for w in itertools.product(range(1, 5), repeat=s):
        base = [sum(vi*wi for vi, wi in zip(b[o], w)) for o in range(n)]
        M = max(base[o] for o in range(n) if not parents[o])
        if M == 0:
            continue
        for q in range(n):
            n_w = sum(vi*wi for vi, wi in zip(N[q], w))
            defect = M*a[q]-n_w
            assert defect >= 0
            assert (defect == 0) == (base[root[q]] == M and b[q] == b[root[q]])
            defects += 1
    cases += 1
print("generated proximity configurations and satellite centers:", cases, satellites)
print("free plateau centers and weighted defect checks:", plateaux, defects)
