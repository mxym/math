#!/usr/bin/env python3
"""Exact companion for the positive theorem, using dense rational quotients."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import lcm
from random import Random


def reduction(cols, b):
    n = len(cols)
    a = [list(row) for row in zip(*cols, b)]
    k, pivots = 0, []
    for j in range(n):
        i = next((i for i in range(k, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[k] = a[k], a[i]
        a[k] = [v / a[k][j] for v in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                c = a[i][j]
                a[i] = [u - c*v for u, v in zip(a[i], a[k])]
        pivots.append(j)
        k += 1
    assert all(not row[-1] for row in a[k:]), 'out of span'
    return a, pivots


def solve(cols, b):
    a, pivots = reduction(cols, b)
    v = [F(0)] * len(cols)
    for i, j in enumerate(pivots):
        v[j] = a[i][-1]
    return v


def kernel(cols, dim):
    a, pivots = reduction(cols, [F(0)]*dim)
    for j in range(len(cols)):
        if j not in pivots:
            v = [F(0)]*len(cols)
            v[j] = F(1)
            for i, k in enumerate(pivots):
                v[k] = -a[i][j]
            yield v


def observe(cols, v, dim):
    return [sum((a*b for a, b in zip(row, v) if a and b), F(0))
            for row in zip(*cols)] if cols else [F(0)]*dim


def powers(f, m):
    f = list(map(F, f))
    v = [F(1)] + [F(0)]*(len(f)-1)
    out = [v]
    while len(out) <= m:
        v = [u-v[-1]*a for u, a in zip([F(0)]+v[:-1], f)]
        out.append(v)
    return out


def sub(a, b):
    return [i-j for i, j in zip(a, b)]


def test(f, q, L, W, rng):
    d = len(f)
    hull = W[-1]+1
    v = powers(f, max(hull+q+2*L, q+d+L))
    cb = [sub(v[i+q], v[i]) for i in range(d)]
    _, pivots = reduction(cb, [F(0)]*d)
    C = [cb[i] for i in pivots]
    xl = [v[L+i] for i in range(d)]
    Cback = [solve(xl, c) for c in C]

    starts = list(range(0, hull, L))
    if hull-starts[-1] < L:
        starts.pop()
    assert starts
    block = [min(a//L, len(starts)-1) for a in range(hull)]
    Q = [[] for _ in starts]
    for i, a in enumerate(W):
        Q[block[a]].append(i)
    local = [[v[W[i]-s] for i in ids] for s, ids in zip(starts, Q)]
    C_lifts = [[solve(l, c) for c in C] for l in local]
    C_back_lifts = [[solve(l, c) for c in Cback] for l in local]
    out, counts = [], [0, 0, 0, 0]

    def new():
        return [F(0)]*len(W)

    def place(buf, j, vals, times=1):
        for i, value in zip(Q[j], vals):
            buf[i] += times*value

    for j, l in enumerate(local):
        for z in kernel(l, d):
            buf = new()
            place(buf, j, z)
            out.append(buf)
            counts[0] += 1
        if j+1 < len(local):
            for z, w in zip(C_lifts[j], C_back_lifts[j+1]):
                buf = new()
                place(buf, j, z)
                place(buf, j+1, w, -1)
                out.append(buf)
                counts[1] += 1

    cached = {}
    def telescope(buf, a, b, times=-1):
        assert 0 <= a <= b < hull and (b-a) % q == 0
        for a in range(a, b, q):
            j = block[a]
            k = a-starts[j]
            key = j, k
            if key not in cached:
                cached[key] = solve(local[j], sub(v[k+q], v[k]))
            place(buf, j, cached[key], times)

    phases = defaultdict(list)
    for i, a in enumerate(W):
        phases[a % q].append(i)
    for ids in phases.values():
        for i, j in zip(ids, ids[1:]):
            buf = new()
            buf[j] += 1
            buf[i] -= 1
            telescope(buf, W[i], W[j])
            out.append(buf)
            counts[2] += 1

    rr = sorted(phases)
    for z in kernel([v[r] for r in rr]+C, d):
        z = z[:len(rr)]
        c0 = observe([v[r] for r in rr], z, d)
        buf = new()
        place(buf, 0, solve(local[0], c0), -1)
        for r, b in zip(rr, z):
            i = phases[r][0]
            buf[i] += b
            telescope(buf, r, W[i], -b)
        out.append(buf)
        counts[3] += 1

    Qabs = [v[a] for a in W]
    assert all(not any(observe(Qabs, col, d)) for col in out)
    rank = len(reduction(Qabs, [F(0)]*d)[1])
    assert len(reduction(out, new())[1]) == len(W)-rank
    D = lcm(*(z.denominator for col in out for z in col))
    zz = [[int(x*D) for x in col] for col in out]
    for col in out:
        assert all((D*x).denominator == 1 for x in col)
    rowmass = max((sum(map(abs, row)) for row in zip(*zz)), default=0)
    a0 = [rng.randrange(-10, 11) for a in W]
    u = [F(rng.randrange(-20,21), rng.randrange(1,11)) for col in out]
    a1 = [b+sum(x*y for x,y in zip(row, u)) for b,row in zip(a0,zip(*zz))]
    a2 = [b+sum(x*round(y) for x,y in zip(row,u)) for b,row in zip(a0,zip(*zz))]
    if out:
        assert max(abs(a-b) for a,b in zip(a1,a2)) <= F(rowmass,2)
        assert observe(Qabs, a1, d) == observe(Qabs, a2, d) == observe(Qabs, a0, d)
    return counts, rowmass


def main():
    rng = Random(112805)
    configs = [([F(-3,2)], 1, 4, 2), ([1,-1,-1], 2, 6, 2),
               ([1,-2,2,-2], 4, 8, 2), ([-1,0,0,0],4,8,2)]
    count, sums, bounds = 0, [0]*4, []
    for f,q,L,g in configs:
        v = powers(f, L+q+len(f))
        c = [sub(v[k+q], v[k]) for k in range(len(f))]
        valid = 0
        for a in product((0,1), repeat=L):
            if all(any(a[i:i+g]) for i in range(L-g+1)):
                p = [v[i] for i in range(L) if a[i]]
                for x in c:
                    solve(p, x)
                valid += 1
        bounds.append(valid)
        for j in range(9):
            if j == 0:
                W = sorted({0,1,39,*range(0,41,2)})
            elif j == 1:
                W = sorted({0,37,*range(0,39,2)})
            else:
                W = [0]
                for _ in range(15+j):
                    W.append(W[-1]+rng.randrange(1,g+1))
            s, mass = test(f,q,L,W,rng)
            assert mass >= 0
            sums = [x+y for x,y in zip(sums,s)]
            count += 1
    assert all(sums)
    print('{} exact windows and roundings; {} local masks; moves {} PASS'
          .format(count, sum(bounds), '/'.join(map(str,sums))))


if __name__ == '__main__':
    main()
