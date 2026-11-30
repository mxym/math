#!/usr/bin/env python3
"""Exact recognition, transfer, and projector replays for threshold stars."""
from itertools import combinations, permutations, product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def coords(a):
    while a:
        yield (a & -a).bit_length() - 1
        a &= a - 1


def dot(a, b):
    return (a & b).bit_count() & 1


def star(r, orders, rng):
    t = len(orders)
    cl = [0] * r
    nb = []
    for j, order in enumerate(orders, 1):
        threshold = list(range(1, r))
        if rng.randrange(2):
            threshold += [0, r]
        if r > 2 and rng.randrange(2):
            threshold += [rng.randrange(r + 1)]
        for p in threshold:
            cl.append(j)
            nb.append(sum(1 << x for x in order[p:]))
    m = len(cl)
    d = [rng.randrange(2) for _ in range(t + 1)]
    between = {(i, j): rng.randrange(2) for i, j in combinations(range(1, t + 1), 2)}
    H = [d[cl[i]] << i for i in range(m)]
    for i, j in combinations(range(m), 2):
        u, v = cl[i], cl[j]
        if u == v:
            z = 1 ^ d[u]
        elif u:
            z = between[u, v]
        else:
            z = (nb[j-r] >> i) & 1
        if z:
            H[i] |= 1 << j
            H[j] |= 1 << i
    return H, cl


def extremes(S, order):
    a = [i for i in order if i in S]
    return {a[0], a[-1]}


def four_point(r, orders):
    for q in combinations(range(r), 4):
        S = set(q)
        C = S.copy()
        for p in orders:
            C &= extremes(S, p)
        if not C:
            return False
    return True


def syndrome(cl, a):
    e = 0
    for i in coords(a):
        e ^= 1 << cl[i]
    return e


def support_witness(H, cl):
    return next((a for a in range(1, 1 << len(H))
                 if not syndrome(cl, a) and all(not dot(H[i], a) for i in coords(a))), 0)


def direct_center_leaf_search(r, H, cl):
    # No consecutive-pair formula: enumerate the even subsets of actual leaves.
    k = max(cl) + 1
    full = (1 << r) - 1
    for S in range(1, 1 << r):
        if S.bit_count() & 1:
            continue
        reachable = {0}
        for j in range(1, k):
            elig = [H[i] & S for i in range(r, len(H)) if cl[i] == j and dot(H[i], S)]
            choices = {0}
            odd = set()
            for b in elig:
                choices, odd = choices | {x ^ b for x in odd}, odd | {x ^ b for x in choices}
            reachable = {u ^ v for u in reachable for v in choices}
        if S in reachable:
            return False
    return True


def peel_order(r, H, cl, orders):
    C, L = set(range(r)), set(range(r, len(H)))
    prefix = []
    while True:
        mask = sum(1 << x for x in C)
        done = [i for i in sorted(L) if H[i] & mask in (0, mask)]
        prefix.extend(done)
        L.difference_update(done)
        if len(C) <= 3:
            return prefix, sorted(C), sorted(L)
        Q = C.copy()
        for p in orders:
            Q &= extremes(C, p)
        if not Q:
            return None
        v = min(Q)
        prefix.append(v)
        C.remove(v)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def giz(X, phase):
    a, b = X
    return ((a, b), (-b, a), (-a, -b), (b, -a))[phase % 4]


def weight(X, w, phase):
    return giz((X[0] * w, X[1] * w), phase)


def sphase(H, a):
    diag = sum((H[i] >> i) & 1 for i in coords(a))
    off = sum(dot(H[i] & ((1 << i) - 1), a) for i in coords(a))
    return (diag + 2 * off) % 4


def amplitude_brute(H, cl, lr, w):
    out = {}
    for x in range(1 << len(H)):
        amp = 1
        for i in range(len(H)):
            amp *= w[i][(x >> i) & 1]
        val = giz((amp, 0), -sphase(H, x) + 2 * dot(lr, x))
        e = syndrome(cl, x)
        out[e] = add(out.get(e, (0, 0)), val)
    return out


def advance(H, cl, lr, w, table, next_vertex, left):
    i = next_vertex
    k = max(cl) + 1
    representative = {}
    for j in left:
        r = cl[j]
        if r in representative:
            assert (H[i] >> j & 1) == (H[i] >> representative[r] & 1)
        else:
            representative[r] = j
    update = sum(((H[i] >> j) & 1) << c for c, j in representative.items())
    out = {}
    for (s, u), z in table.items():
        key0 = s, u
        key1 = s ^ (1 << cl[i]), u ^ update
        val0 = weight(z, w[i][0], 0)
        val1 = weight(z, w[i][1], -((H[i] >> i) & 1) + 2 * ((lr >> i & 1) ^ (u >> cl[i] & 1)))
        out[key0] = add(out.get(key0, (0, 0)), val0)
        out[key1] = add(out.get(key1, (0, 0)), val1)
    assert len(out) <= 4 ** k
    return out


def amplitude_fast(H, cl, lr, w, decomp):
    prefix, tail, leaves = decomp
    enlarged = prefix + tail + leaves
    table = {(0, 0): (1, 0)}
    for j, i in enumerate(prefix):
        table = advance(H, cl, lr, w, table, i, enlarged[j + 1:])
    out = {}
    for p in range(1 << len(tail)):
        x = sum(1 << tail[j] for j in coords(p))
        scale = 1
        for j, i in enumerate(tail):
            scale *= w[i][(p >> j) & 1]
        its_e = syndrome(cl, x)
        new_table = {}
        for (s, u), z in table.items():
            phase = -sphase(H, x) + 2 * (dot(its_e, u) ^ dot(lr, x))
            new_table[s ^ its_e, u] = weight(z, scale, phase)
        new_signs = lr
        for j in leaves:
            new_signs ^= dot(H[j], x) << j
        for j, i in enumerate(leaves):
            new_table = advance(H, cl, new_signs, w, new_table, i, leaves[j + 1:])
        for (s, u), z in new_table.items():
            out[s] = add(out.get(s, (0, 0)), z)
    return out


def direct_project(H, cl, lr, w, out):
    # Full signed group action in the physical computational basis;
    # no output coefficient sum is used to produce the projector.
    m = len(H)
    V = [a for a in range(1 << m) if not syndrome(cl, a)]
    amplitudes = []
    for x in range(1 << m):
        ge = 1
        for i in range(m):
            ge *= w[i][(x >> i) & 1]
        amplitudes.append(ge)
    for x in range(1 << m):
        z = (0, 0)
        for a in V:
            vi = x ^ a
            ph = sphase(H, x) - sphase(H, vi) + 2 * dot(lr, a)
            z = add(z, giz((amplitudes[vi], 0), ph))
        ph = sphase(H, x) + 2 * dot(lr, x)
        assert z == giz(out[syndrome(cl, x)], ph)
    return 1 << m


def main():
    rng = Random(923127)
    passed = failed = full = transfers = projections = 0
    seeds = [[(0, 1, 2), (1, 0, 2), (0, 2, 1)]]
    for r in range(3, 8):
        p = tuple(range(r))
        for t in range(1, 5):
            seeds.append([p]*t)
            for _ in range(45):
                seeds.append([tuple(rng.sample(range(r), r)) for _ in range(t)])
    for orders in seeds:
        r = len(orders[0])
        H, cl = star(r, orders, rng)
        truth = four_point(r, orders)
        assert truth == direct_center_leaf_search(r, H, cl)
        dec = peel_order(r, H, cl, orders)
        assert truth == (dec is not None)
        if len(H) <= 13:
            assert truth == (support_witness(H, cl) == 0)
            full += 1
        if not truth:
            failed += 1
            continue
        passed += 1
        if len(H) > 14:
            continue
        lr = rng.randrange(1 << len(H))
        w = [tuple(rng.choice((-a, a)) for a in rng.choice(((3, 4), (4, 3))))
             for _ in H]
        fast = amplitude_fast(H, cl, lr, w, dec)
        direct = amplitude_brute(H, cl, lr, w)
        assert direct == fast
        assert sum(a*a+b*b for a, b in direct.values()) == 5 ** (2 * len(H))
        transfers += len(direct)
        if len(H) <= 8:
            projections += direct_project(H, cl, lr, w, fast)
    # Triple residual: no common extreme, but exact uniformity still holds.
    order = seeds[0]
    assert not set.intersection(*(extremes({0, 1, 2}, p) for p in order))
    # Four point patterns for two arms, independently by exact matrices.
    c = 0
    for p in permutations(range(4)):
        orders = [tuple(range(4)), p]
        H, cl = star(4, orders, rng)
        assert four_point(4, orders) == (not support_witness(H, cl))
        c += int(not four_point(4, orders))
    assert c == 4
    assert passed > 200 and failed > 200 and projections > 100
    print("order families", passed, failed, "full support scans", full)
    print("Gaussian-integer vector entries", transfers, "physical projector entries", projections)
    print("PASS threshold-star record")


if __name__ == "__main__":
    main()
