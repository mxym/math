#!/usr/bin/env python3
"""Finite replay of support, rank, path compilation and Tutte identities."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

rng = Random(0x571A7)

def xor(xs):
    out = 0
    for x in xs:
        out ^= x
    return out

def bits(mask, n):
    return (i for i in range(n) if mask >> i & 1)

def syn(mask, cols):
    return xor(cols[i] for i in bits(mask, len(cols)))

def brute_binary(n, edges, cols):
    return [a for a in range(1 << n)
            if not syn(a, cols) and
            all(not (a >> u & 1) or (a >> v & 1) for u, v in edges)]

def components(n, edges):
    nxt = dict(edges)
    prev = {v: u for u, v in edges}
    live = set(range(n))
    paths, cycles = [], []
    for i in range(n):
        if i in prev:
            continue
        seq = []
        while i is not None:
            seq.append(i)
            live.remove(i)
            i = nxt.get(i)
        paths.append(seq)
    while live:
        i = min(live)
        seq = []
        while i in live:
            live.remove(i)
            seq.append(i)
            i = nxt[i]
        cycles.append(seq)
    return paths, cycles

def syndrome_options(paths, cycles, cols):
    def path_options(p):
        out, s = [(0, 0)], 0
        for k, i in enumerate(reversed(p), 1):
            s ^= cols[i]
            out.append((s, k))
        return out
    return ([path_options(p) for p in paths] +
            [[(0, 0), (xor(cols[i] for i in c), len(c))] for c in cycles])

def by_components(n, edges, cols):
    paths, cycles = components(n, edges)
    span = {0}
    for cyc in cycles:
        g = xor(cols[i] for i in cyc)
        if g in span:
            return False
        span |= {g ^ x for x in span}
    # Exhaustive coset representative is independent of any elimination code.
    def project(s):
        return min(s ^ z for z in span)
    lists = [[(project(s), bool(w)) for s, w in l]
             for l in syndrome_options(paths, [], cols)]
    mid = (len(lists) + 1) // 2
    def table(part):
        t = {}
        for options in product(*part):
            s = xor(a for a, _ in options)
            t[s] = t.get(s, False) or any(b for _, b in options)
        return t
    p, q = table(lists[:mid]), table(lists[mid:])
    return not any(p[s] or q[s] for s in p.keys() & q.keys())

def enumerator_by_components(n, edges, cols):
    paths, cycles = components(n, edges)
    dp = {(0, 0): 1}
    for options in syndrome_options(paths, cycles, cols):
        nxt = defaultdict(int)
        for (s, w), c in dp.items():
            for t, u in options:
                nxt[s ^ t, w + u] += c
        dp = nxt
    return {w: c for (s, w), c in dp.items() if s == 0}

def random_components(n):
    u, v = list(range(n)), list(range(n))
    rng.shuffle(u)
    rng.shuffle(v)
    return list(zip(u, v))[:rng.randrange(n + 1)]

component_count = 0
for n in range(1, 10):
    for _ in range(91):
        edges = random_components(n)
        paths, _ = components(n, edges)
        assert len(paths) == n - len(edges)
        cols = [rng.randrange(1 << rng.randrange(7)) for _ in range(n)]
        a = brute_binary(n, edges, cols)
        assert by_components(n, edges, cols) == (a == [0])
        assert enumerator_by_components(n, edges, cols) == Counter(v.bit_count() for v in a)
        component_count += 1
assert not by_components(1, [], [0])  # distinct empty and nonempty zero labels
assert not by_components(3, [(0, 1), (1, 0), (2, 2)], [1, 2, 3])
assert by_components(3, [(0, 1), (1, 0), (2, 2)], [1, 2, 4])

def compile_real_lists(lists, d):
    # Build the path from its terminal backward; new arcs point toward index t-1.
    r, cols, edges = len(lists), [], []
    for j, l in enumerate(lists):
        flag = ((1 << j if j < r - 1 else 0)
                ^ (1 << (j - 1) if j > 0 else 0)) << d
        old = 0
        for t, s in enumerate(l):
            if t:
                edges.append((len(cols), len(cols) - 1))
            s ^= flag
            cols.append(s ^ old)
            old = s
    return len(cols), edges, cols

list_count = 0
for r in range(1, 7):
    for _ in range(69):
        d = rng.randrange(8)
        lists = [[rng.randrange(1 << d) for _ in range(rng.randrange(1, 5))]
                 for _ in range(r)]
        truth = any(not xor(s) for s in product(*lists))
        n, edges, cols = compile_real_lists(lists, d)
        assert by_components(n, edges, cols) != truth
        if n <= 10:
            assert (len(brute_binary(n, edges, cols)) > 1) == truth
        list_count += 1

sat_count = 0
for v in range(1, 8):
    for _ in range(44):
        k = rng.randrange(1, v + 1)
        clauses = [[(rng.randrange(v), rng.randrange(2))
                    for _ in range(rng.randrange(1, 4))]
                   for _ in range(rng.randrange(11))]
        v_groups = [list(range(j, v, k)) for j in range(k)]
        c_groups = [clauses[j::k] for j in range(k)]
        relevant = [sorted({i for c in g for i, _ in c}) for g in c_groups]
        overlaps = [(j, i) for j, group in enumerate(relevant) for i in group]
        idx = {p: o for o, p in enumerate(overlaps)}
        assert len(idx) == len(overlaps)
        variable_lists, clause_lists = [], []
        for group in v_groups:
            variable_lists.append([
                sum(int(b) << idx[j, i] for i, b in zip(group, x)
                    for j in range(k) if (j, i) in idx)
                for x in product(range(2), repeat=len(group))])
        for j, group in enumerate(c_groups):
            l = []
            for mask in range(1 << len(relevant[j])):
                assignment = {i: mask >> z & 1 for z, i in enumerate(relevant[j])}
                if all(any(assignment[i] == b for i, b in c) for c in group):
                    l.append(sum(assignment[i] << idx[j, i] for i in relevant[j]))
            clause_lists.append(l)
        truth = any(all(any(((a >> i) & 1) == b for i, b in c) for c in clauses)
                    for a in range(1 << v))
        if all(clause_lists):
            n, edges, cols = compile_real_lists(variable_lists + clause_lists, len(idx))
            assert by_components(n, edges, cols) != truth
        else:
            assert not truth
        sat_count += 1

def wt(a):
    return sum(bool(x) for x in a)

def apply(F, rows, a):
    return tuple(sum(x * y for x, y in zip(row, a)) % F for row in rows)

lift_count = 0
for q in (2, 3, 5):
    for n in range(1, 4):
        for _ in range(44):
            N = [[rng.randrange(q) for _ in range(n)] for _ in range(n)]
            C = [[rng.randrange(q) for _ in range(n)] for _ in range(rng.randrange(n + 1))]
            W = []
            for a in product(range(q), repeat=n):
                b = apply(q, N, a)
                if not any(apply(q, C, a)) and all(x or not y for x, y in zip(a, b)):
                    W.append(a + b)
            # Check the new pure-linear constraints independently on the full domain.
            rows = [c + [0] * n for c in C]
            rows += [[-x for x in row] + [int(i == j) for j in range(n)]
                     for i, row in enumerate(N)]
            V = [v for v in product(range(q), repeat=2*n)
                 if all(v[i] or not v[n+i] for i in range(n))
                 and not any(apply(q, rows, v))]
            assert W == V
            assert all(wt(v[:n]) <= wt(v) for v in V)
            counts = Counter(wt(v) for v in V if any(v))
            B = q ** (n + 1)
            T = sum(c * B ** (2*n-j) for j, c in counts.items())
            assert all((T // B ** (2*n-j)) % B == counts[j] for j in range(1, 2*n+1))
            lift_count += 1

def graph_parts(v, E):
    par = list(range(v))
    def root(i):
        while i != par[i]:
            i = par[i]
        return i
    for i, j in E:
        par[root(i)] = root(j)
    return len({root(i) for i in range(v)})

def edge_image(v, E, q):
    # Over F4 the additive law is XOR in a polynomial basis.
    return {tuple(x[i] ^ x[j] if q == 4 else (x[i] - x[j]) % q for i, j in E)
            for x in product(range(q), repeat=v)}

graph_count, color_count = 0, 0
for v in range(1, 6):
    edges = list(combinations(range(v), 2))
    for m in range(1 << len(edges)):
        E = [edges[i] for i in bits(m, len(edges))]
        n = len(E)
        L2 = edge_image(v, E, 2)
        cut_sum = sum(1 << (n-wt(a)) for a in L2)
        G = graph_parts(v, E)
        tutte = sum(1 << (graph_parts(v, [E[i] for i in bits(A, n)]) - G)
                    for A in range(1 << n))
        assert cut_sum == tutte
        graph_count += 1
        if n and (v <= 4 or m % 37 == 0):
            for q in (3, 4, 5):
                L = edge_image(v, E, q)
                proper = sum(all(x[i] != x[j] for i, j in E)
                             for x in product(range(q), repeat=v))
                assert sum(all(a) for a in L) * q**G == proper
                color_count += 1

print("PASS: components/list-path/SAT-block/lifts/Tutte/color =",
      component_count, list_count, sat_count, lift_count, graph_count, color_count)
