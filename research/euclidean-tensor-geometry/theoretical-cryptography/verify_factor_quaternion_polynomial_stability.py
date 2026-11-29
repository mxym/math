#!/usr/bin/env python3
"""Exact multipartite and quaternion checks for polynomial stability."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise SystemExit("Run this checker without -O.")


def topo(out):
    n = len(out)
    ins = [0] * n
    for row in out:
        for i in range(n):
            ins[i] += (row >> i) & 1
    ready = [i for i, d in enumerate(ins) if not d]
    seq = []
    while ready:
        a = ready.pop()
        seq.append(a)
        for b in range(n):
            if (out[a] >> b) & 1:
                ins[b] -= 1
                if not ins[b]:
                    ready.append(b)
    return seq if len(seq) == n else None


def short_cycle(out):
    n = len(out)
    for i in range(n):
        for j in range(n):
            if not (out[i] >> j) & 1:
                continue
            for k in range(n):
                if k == i or not (out[j] >> k) & 1:
                    continue
                if (out[k] >> i) & 1:
                    return True
                for l in range(n):
                    if l != j and (out[k] >> l) & 1 and (out[l] >> i) & 1:
                        return True
    return False


def parts(n, least=1):
    if not n:
        yield ()
    for a in range(least, n + 1):
        for tail in parts(n - a, a):
            yield (a, *tail)


def graph_checks():
    test = 0
    for n in range(1, 7):
        for p in parts(n):
            cols = [i for i, t in enumerate(p) for _ in range(t)]
            edges = [(i, j) for i, j in combinations(range(n), 2) if cols[i] != cols[j]]
            for mask in range(1 << len(edges)):
                out = [0] * n
                for c, (i, j) in enumerate(edges):
                    if (mask >> c) & 1:
                        i, j = j, i
                    out[i] |= 1 << j
                assert (topo(out) is None) == short_cycle(out)
                test += 1
    print("multipartite orientations:", test)


ONE = (F(1), F(0), F(0), F(0))


def mul(a, b):
    w, x, y, z = a
    W, X, Y, Z = b
    return (w*W-x*X-y*Y-z*Z, w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W)


def add(q, r):
    return tuple(x + y for x, y in zip(q, r))


def sub(q, r):
    return tuple(x - y for x, y in zip(q, r))


def scale(q, c):
    return tuple(c * x for x in q)


def conj(q):
    return (q[0], -q[1], -q[2], -q[3])


def sq(q):
    return sum(x*x for x in q)


def abs1(q):
    return sum(abs(a) for a in q)


def projdist2(q, r):
    return min(sq(add(q, r)), sq(sub(q, r)))


def axis(u, v):
    norm = 1 + u*u + v*v
    return (F(0), (1-u*u-v*v)/norm, 2*u/norm, 2*v/norm)


def qword(L, axes, order, values):
    for j in order:
        a, b = values[j]
        L = mul(L, add(scale(ONE, a), scale(axes[j], b)))
    return L


def extract(U, pair, lam):
    n = len(U)
    par = list(range(n))

    def root(i):
        while i != par[i]:
            i = par[i]
        return i

    for i, j in combinations(range(n), 2):
        if projdist2(U[i], U[j]) <= (8 * lam)**2:
            par[root(j)] = root(i)
    cls = [root(i) for i in range(n)]
    out = [0] * n
    for i, j in combinations(range(n), 2):
        if cls[i] == cls[j]:
            continue
        a = sq(sub(pair[i, j], mul(U[i], U[j])))
        b = sq(sub(pair[i, j], mul(U[j], U[i])))
        assert a != b
        if a > b:
            i, j = j, i
        out[i] |= 1 << j
    order = topo(out)
    assert order is not None
    return cls, order


def word_checks():
    rng = Random(102091532)
    values = [(F(1), F(0)), (F(3, 5), F(4, 5)), (F(5, 13), F(-12, 13)),
              (F(0), F(1)), (F(8, 17), F(15, 17))]
    centers = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
    lam = F(1, 100000)
    rotations = tested = inversions = moved_first = 0
    one, deriv = (F(1), F(0)), (F(0), F(1))
    for sample in range(220):
        n = rng.randrange(3, 10)
        L = (F(3, 5), F(4, 5), F(0), F(0))
        true_order = list(range(n))
        rng.shuffle(true_order)
        pos = [true_order.index(i) for i in range(n)]
        U, obs = [], []
        for i in range(n):
            if sample < 30:
                u = (3 * i - n) * lam
                v = rng.randrange(-1, 2) * lam
            else:
                u, v = rng.choice(centers)
                u += rng.randrange(-30, 31) * lam
                v += rng.randrange(-4, 5) * lam
            sign = rng.choice((-1, 1))
            q = scale(axis(u, v), sign)
            h = scale(axis(u + lam / 200, v - lam / 200), sign)
            assert sq(q) == sq(h) == 1 and sq(sub(q, h)) <= (lam / 30)**2
            U.append(q)
            obs.append(h)
        pair = {}
        for i, j in combinations(range(n), 2):
            a, b = (i, j) if pos[i] < pos[j] else (j, i)
            pair[i, j] = add(mul(U[a], U[b]), (F((-1)**i, 500)*lam, F(0), F(0), F(0)))
        old_cls, order = extract(obs, pair, lam)
        j0 = order[0]
        moved_first += (j0 != true_order[0])
        target = [rng.choice(values) for _i in range(n)]
        p0 = [one] * n
        p0[j0] = target[j0]
        L1 = qword(L, U, true_order, p0)
        assert L1 == qword(L, U, [j0], target)
        remaining = sorted(order[1:])
        ij = {i: k for k, i in enumerate(remaining)}

        def jet(index):
            pts = p0[:]
            for i in index:
                pts[i] = deriv
            return mul(conj(L1), qword(L, U, true_order, pts))

        V = {i: jet([i]) for i in remaining}
        for i in remaining:
            assert V[i][0] == 0 and sq(V[i]) == 1
            if old_cls[i] != old_cls[j0]:
                assert V[i] == U[i]
            else:
                assert sq(sub(V[i], U[i])) <= (32 * n * lam)**2
                rotations += (V[i] != U[i])
        pairs1 = {(ij[i], ij[k]): jet([i, k]) for i, k in combinations(remaining, 2)}
        cls1, loc_order = extract([V[i] for i in remaining], pairs1, lam)
        new_order = [remaining[i] for i in loc_order]
        p_old = {i: order.index(i) for i in remaining}
        p_new = {i: new_order.index(i) for i in remaining}
        bound = sum(abs1(sub(V[i], U[i])) for i in remaining)
        for i, k in combinations(remaining, 2):
            flip = (p_old[i] < p_old[k]) != (p_new[i] < p_new[k])
            if flip:
                assert old_cls[i] == old_cls[k] or cls1[ij[i]] == cls1[ij[k]]
                comm = sub(mul(V[i], V[k]), mul(V[k], V[i]))
                assert sq(comm) <= (128 * n * lam)**2
                bound += abs1(comm)
                inversions += 1
        wp = qword(L, U, order, target)
        wr = qword(L1, V, new_order, target)
        assert sq(sub(wp, wr)) <= bound*bound
        tested += 1
    assert rotations and inversions and moved_first
    print("reanchor cases, moved initial sites, rotated near axes, safe swaps:",
          tested, moved_first, rotations, inversions)


if __name__ == "__main__":
    graph_checks()
    word_checks()
    print("PASS")
