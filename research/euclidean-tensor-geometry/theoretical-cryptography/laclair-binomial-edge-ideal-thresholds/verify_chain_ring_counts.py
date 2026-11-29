#!/usr/bin/env python3
"""Direct determinant enumeration over several unrelated small chain rings."""
from collections import Counter
from itertools import combinations, product


def poly_multiply(p, length, mode, a, b):
    if mode == "mixed":
        return a * b % (p ** length)
    if mode == "ramified":
        # (Z/4)[pi]/(pi^2-2), digits a = constant + 4*linear
        u, v = a % 4, a // 4
        w, x = b % 4, b // 4
        return (u * w + 2 * v * x) % 4 + 4 * ((u * x + v * w) % 4)
    if p == 4:
        def mul4(x, y):
            z = (x if y & 1 else 0) ^ ((x << 1) if y & 2 else 0)
            return z ^ (7 if z & 4 else 0)
        vals = [0] * length
        for i in range(length):
            for j in range(length-i):
                vals[i+j] ^= mul4((a >> (2*i)) & 3, (b >> (2*j)) & 3)
        return sum(x << (2*i) for i, x in enumerate(vals))
    vals = [0] * length
    for i in range(length):
        for j in range(length-i):
            vals[i+j] += (a // p**i % p) * (b // p**j % p)
    return sum((x % p) * p**i for i, x in enumerate(vals))


def valuation(p, length, mode, a):
    if mode == "ramified":
        u, v = a % 4, a // 4
        t = 0 if u % 2 else 2 if u else 4
        s = 1 if v % 2 else 3 if v else 4
        return min(t, s)
    out = 0
    while out < length and a % p == 0:
        out += 1
        a //= p
    return out


def via_components(n, edges, L, q):
    counts = {}
    for d in product(range(L+1), repeat=n):
        s = sum(x > 0 for x in d)
        cs = []
        for t in range(1, L+1):
            unvisited = {i for i in range(n) if d[i] >= t}
            adj = {i: [] for i in unvisited}
            for u, v in edges:
                if d[u] + d[v] >= L+t:
                    adj[u].append(v)
                    adj[v].append(u)
            c = 0
            while unvisited:
                stack = [unvisited.pop()]
                c += 1
                while stack:
                    for i in adj[stack.pop()]:
                        if i in unvisited:
                            unvisited.remove(i)
                            stack.append(i)
            cs.append(c)
        counts[d] = (q-1)**s * (q+1)**cs[0] * q**(sum(d)-s+sum(cs[1:]))
    return counts


def panel(q, L, n, mode):
    assert mode != "ramified" or (q,L)==(2,4)
    r = q**L
    mult = [[poly_multiply(q,L,mode,a,b) for b in range(r)] for a in range(r)]
    columns = list(product(range(r), repeat=2))
    dcol = [L-min(valuation(q,L,mode,a), valuation(q,L,mode,b)) for a,b in columns]
    detzero = [bytes(mult[a][d] == mult[b][c] for c,d in columns) for a,b in columns]
    possible = list(combinations(range(n),2))
    histogram = Counter()
    for tup in product(range(len(columns)), repeat=n):
        good = sum((1 << k) for k,(u,v) in enumerate(possible) if detzero[tup[u]][tup[v]])
        histogram[tuple(dcol[i] for i in tup),good] += 1
    count = 1 << len(possible)
    observed = [Counter() for _ in range(count)]
    for (d,good), m in histogram.items():
        e = good
        while True:
            observed[e][d] += m
            if e == 0:
                break
            e = (e-1) & good
    strata = 0
    for bits, raw in enumerate(observed):
        edges = [e for i,e in enumerate(possible) if bits & (1 << i)]
        target = via_components(n,edges,L,q)
        assert target == raw, (q,L,n,mode,bits)
        strata += len(target)
    return count,strata,len(columns)**n


panels = [
    (2,1,0,"equal"), (2,3,1,"mixed"), (2,1,4,"equal"), (2,2,4,"equal"),
    (2,2,4,"mixed"), (2,3,3,"equal"), (2,3,3,"mixed"), (2,4,2,"ramified"),
    (2,4,2,"equal"), (3,1,4,"equal"), (3,2,3,"equal"), (3,2,3,"mixed"),
    (4,1,4,"equal"), (4,2,2,"equal"),
]
results = [panel(*case) for case in panels]
print("chain-ring panels:", len(results), "labelled graphs:", sum(r[0] for r in results),
      "valuation strata:", sum(r[1] for r in results), "column tuples:", sum(r[2] for r in results))
print("ramified panel (graphs, strata, tuples):", *results[7])
