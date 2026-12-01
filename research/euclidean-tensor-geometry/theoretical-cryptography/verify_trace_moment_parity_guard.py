#!/usr/bin/env python3
"""Exact finite checks for FactorTraceMomentParityGuard.md."""
from collections import deque
from itertools import combinations, product


def edge_subsets(n, k):
    for j in range(k+1):
        for group in combinations(range(n), j):
            yield sum(1 << i for i in group)


def torus(m):
    i = lambda y, x: (y % m)*m+x % m
    edges = {(min(u, v), max(u, v))
             for y, x in product(range(m), repeat=2)
             for u in [i(y, x)]
             for v in [i(y+1, x), i(y, x+1)]}
    return m*m, sorted(edges)


def is_cut(n, edges, f):
    """Recover the small side via binary edge consistency."""
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        b = (f >> i) & 1
        adj[u].append((v, b))
        adj[v].append((u, b))
    labels = [None]*n
    labels[0] = 0
    queue = deque([0])
    while queue:
        u = queue.popleft()
        for v, b in adj[u]:
            want = labels[u] ^ b
            if labels[v] is None:
                labels[v] = want
                queue.append(v)
            elif labels[v] != want:
                return None
    side = sum(b << i for i, b in enumerate(labels))
    if side.bit_count()*2 > n:
        side ^= (1 << n)-1
    return side


def test_moments(n, edges, rank):
    def boundary(s):
        return sum((((s >> u) ^ (s >> v)) & 1) << i
                   for i, (u, v) in enumerate(edges))

    cutspace = {boundary(s) for s in range(1 << n)}
    gamma = 1 | 2 | 4
    side = {f: is_cut(n, edges, f) for f in edge_subsets(len(edges), 2*rank)}
    for f, s in side.items():
        assert (f in cutspace) == (s is not None)
        if s is not None:
            assert 4*s.bit_count() < n
            assert boundary(s) == f

    def mom(f):
        s = side[f]
        return 0 if s is None else (-1)**((s & gamma).bit_count() % 2)

    seen, info = {}, {}
    for f in edge_subsets(len(edges), rank):
        c = min(f ^ h for h in cutspace)
        rep = seen.setdefault(c, f)
        assert mom(f ^ rep) != 0
        info[f] = (c, mom(f ^ rep))
    for f, g in product(info, repeat=2):
        a, x = info[f]
        b, y = info[g]
        assert mom(f ^ g) == (x*y if a == b else 0)
    for v in range(n):
        star = boundary(1 << v)
        sign = -1 if gamma & (1 << v) else 1
        for f in edge_subsets(len(edges), 2*rank-star.bit_count()):
            assert mom(f ^ star) == sign*mom(f)


def test_mask_and_boundary():
    # A proper subset of the k raw shares has zero expectation even at fixed z.
    k = 5
    for z in [-1, 1]:
        totals = [0]*(1 << k)
        for masks in product([-1, 1], repeat=k-1):
            prod_masks = (-1)**masks.count(-1)
            raw = masks + (z*prod_masks,)
            for s in range(1 << k):
                totals[s] += (-1)**sum(x == -1 and (s >> i) & 1
                                        for i, x in enumerate(raw))
        assert totals[0] == (1 << (k-1))
        assert totals[-1] == z*(1 << (k-1))
        assert all(x == 0 for x in totals[1:-1])
    n = 7
    q = (1 << n)-1
    for f in range(1, q):
        assert all(sum((-1)**((f & x).bit_count() % 2)
                       for x in range(1 << n) if x.bit_count() % 2 == parity) == 0
                   for parity in [0, 1])


def test_native_affine(side, k):
    n, edges = torus(side)
    laws = [1 << i for i in range(len(edges)*k)]
    gates = []
    def accumulator(refs):
        t = len(laws)
        laws.append(0)
        for a in refs:
            gates.append((a, t))
            laws[t] ^= laws[a]
        return t
    z = [accumulator([k*i+j for j in range(k)]) for i in range(len(edges))]
    stars = [[i for i, e in enumerate(edges) if v in e] for v in range(n)]
    p = [accumulator([z[i] for i in star]) for star in stars]
    y = [accumulator([v]) for v in p]
    out = accumulator(y)
    assert laws[out] == 0

    # Lift a fixed mask and odd charge through every native gate at order r=1.
    # A substituted variable is a signed monomial on formal edge signs.
    gamma = 1 | 2 | 4
    initial = len(edges)*k
    subst = [(1, 0)]*len(laws)
    subst[:initial] = [(1, 0) if i % k != k-1 else (1, 1 << (i//k))
                       for i in range(initial)]
    copies = dict(zip(y, range(n)))
    charged = 0
    for a, t in gates:
        c, f = subst[a]
        d, g = subst[t]
        right = (c*d, f ^ g)
        if t in copies:
            v = copies[t]
            sign = -1 if gamma & (1 << v) else 1
            subst[t] = (sign, 0)
            cut = is_cut(n, edges, right[1])
            assert cut == 1 << v
            assert sign == right[0]*(-1)**((cut & gamma).bit_count() % 2)
            charged += 1
        else:
            subst[t] = right
        assert subst[t][1].bit_count() <= 4
    assert charged == n and subst[out] == (-1, 0)


if __name__ == "__main__":
    test_moments(*torus(3), 2)
    test_moments(6, list(combinations(range(6), 2)), 3)
    test_mask_and_boundary()
    test_native_affine(20, 3)
    print("exact cut-space PSD blocks, local charge multipliers, and true boundary moments")
    print("exact native suffix affine output +1 and lifted gated output -1")
