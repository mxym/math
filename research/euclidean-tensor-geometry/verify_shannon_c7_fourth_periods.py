"""Exact fourth-power seven-cycle translation-stabilizer spectrum and equality census. Python 3.10+."""
from itertools import product, permutations, combinations_with_replacement, combinations
from functools import lru_cache
import sys, collections, hashlib

def std(v):
    return min((tuple(sorted((min(j * a % 7, -j * a % 7) for a in v))) for j in (1, 2, 3)))
V = sorted({std(v) for v in combinations_with_replacement(range(4), 4) if sum(v) and std(v)[-1] > 1})

def bits(s):
    while s:
        b = s & -s
        yield (b.bit_length() - 1)
        s -= b
S2 = list(product(range(7), repeat=2))
ALL = (1 << 49) - 1

def planar(a, b):
    """Conflict neighborhoods indexed by equal-coordinate difference, shifted by +2."""
    ds = [set() for _ in range(5)]
    for m, n, r, s in product((-1, 0, 1), repeat=4):
        d = n - m
        ds[d + 2].add(((r - a * m) % 7, (s - b * m) % 7))
    N = [[sum((1 << 7 * ((y + i) % 7) + (z + j) % 7 for i, j in D)) for y, z in S2] for D in ds]
    return N

def canonicalz(v):
    p = next(((i, j) for i, j in combinations(range(4), 2) if v[i] == v[j] and v[i]))
    t = [v[k] * pow(v[p[0]], -1, 7) % 7 for k in range(4) if k not in p]
    return t

def ind(A, N, n):
    """All independent n-subsets of a 49-bit layer; the least selected bit is removed permanently."""
    if not n:
        yield 0
        return
    while A.bit_count() >= n:
        b = A & -A
        i = b.bit_length() - 1
        A ^= b
        for r in ind(A & ~N[i], N, n - 1):
            yield (r | b)

def block(v, N):
    r = 0
    for i in bits(v):
        r |= N[i]
    return r

def solve(idx, size, census):
    """Enumerate whole quotient packings layer by layer. In obstruction mode every leaf is an error."""
    v = V[idx]
    if v[0]:
        a, b = canonicalz(v)
        N = planar(a, b)
    else:
        a, b = (x * pow(v[-1], -1, 7) % 7 for x in v[1:3])
        dif = {((r - a * m) % 7, (s - b * m) % 7) for m, r, s in product((-1, 0, 1), repeat=3)}
        row = [sum((1 << 7 * ((y + i) % 7) + (z + j) % 7 for i, j in dif)) for y, z in S2]
        N = [[0] * 49, row, row, row, [0] * 49]
    for t, y, z in product(range(7), repeat=3):
        pt = (0, t, y, z) if v[0] else (t, y, z, 0)
        direct = any((all(((x + h * w) % 7 in (0, 1, 6) for x, w in zip(pt, v))) for h in range(7)))
        d = (t + 3) % 7 - 3
        assert direct == (abs(d) <= 2 and bool(N[d + 2][0] & 1 << 7 * y + z))
    L = [list(ind(ALL, N[2], k)) for k in range(5)]
    assert not list(ind(ALL, N[2], 5))

    def image(M, y, z):
        return sum((1 << 7 * ((i // 7 + y) % 7) + (i % 7 + z) % 7 for i in bits(M)))
    reps = [sum((1 << j for j, M in enumerate(ls) if min((image(M, y, z) for y, z in S2)) == M)) for ls in L]
    full = [(1 << len(ls)) - 1 for ls in L]
    delta = lambda i, j: (j - i + 3) % 7 - 3
    contain = []
    for ls in L:
        e = [0] * 49
        for j, m in enumerate(ls):
            for i in bits(m):
                e[i] |= 1 << j
        contain.append(e)

    @lru_cache(None)
    def compat(h, j, d, k):
        bad = 0
        for p in bits(block(L[h][j], N[d + 2])):
            bad |= contain[k][p]
        return full[k] ^ bad

    @lru_cache(None)
    def cross(h, k, d):
        return any((compat(h, j, d, k) for j in bits(reps[h])))
    qlist = []
    for q in product(range(5), repeat=7):
        if sum(q) != size:
            continue
        if q != max((tuple((q[(t + j * e) % 7] for j in range(7))) for t in range(7) for e in (-1, 1))):
            continue
        if not all((cross(q[i], q[(i + d) % 7], d) for i in range(7) for d in (1, 2))):
            continue
        qlist.append(q)
    steps = 0
    W = [None] * 7
    cnt = 0
    A, B = v[2:]
    pts = list(product(range(7), repeat=3))
    orbit = {}
    labeled = 0

    def lin(p, e, pt):
        q0 = (0,) + pt
        t = tuple((e * q0[j] for j in p))
        return 49 * ((t[1] - t[0]) % 7) + 7 * ((t[2] - A * t[0]) % 7) + (t[3] - B * t[0]) % 7
    G = [tuple((lin(p, e, t) for t in pts)) for p in permutations(range(4)) if tuple((v[j] for j in p)) == v for e in (-1, 1)] if census else []
    if census:
        normalizer = [(p, s) for p in permutations(range(4)) for s in product((-1, 1), repeat=4) if any((all(((s[i] * v[p[i]] - h * v[i]) % 7 == 0 for i in range(4))) for h in range(1, 7)))]
        assert len(set(G)) == len(normalizer) and all((len(set(g)) == 343 for g in G))
    T = [[1 << 49 * ((a - u) % 7) + 7 * ((b - w) % 7) + (c - y) % 7 for a, b, c in pts] for u, w, y in pts] if census else []

    def save(W):
        """Ambient canonical image, minimizing over translations anchoring any chosen point at zero."""
        words = [49 * i + j for i, x in enumerate(W) for j in bits(x)]
        ms = []
        for g in G:
            F = [g[w] for w in words]
            ms.append(min((sum((T[p][x] for x in F)) for p in F)))
        m = min(ms)
        n = ms.count(m)
        assert m not in orbit or orbit[m] == n
        orbit[m] = n
    for q in qlist:
        lastcnt = cnt

        def dfs(rem, D):
            """Bit domains index every allowable whole-layer mask; restrict neighbors on each assignment."""
            nonlocal steps, cnt
            steps += 1
            if not rem:
                cnt += 1
                if not census:
                    raise AssertionError(('unexpected larger code', v, size, W))
                save(W)
                return
            i = min(bits(rem), key=lambda i: (D[i].bit_count(), -q[i]))
            for j in bits(D[i]):
                dd = D[:]
                ok = True
                for h in bits(rem ^ 1 << i):
                    d = delta(i, h)
                    if abs(d) > 2:
                        continue
                    dd[h] &= compat(q[i], j, d, q[h])
                    if not dd[h]:
                        ok = False
                        break
                if not ok:
                    continue
                W[i] = L[q[i]][j]
                dfs(rem ^ 1 << i, dd)
        D = [full[k] for k in q]
        h = max(range(7), key=lambda i: (q[i], q[(i + 1) % 7], q[(i - 1) % 7]))
        D[h] = reps[q[h]]
        dfs(127, D)
        if cnt - lastcnt:
            d = len({tuple((q[(i + j * e) % 7] for j in range(7))) for i in range(7) for e in (-1, 1)})
            labeled += (cnt - lastcnt) * 49 * d
    if not census:
        assert cnt == 0
        print('EXCLUDE', v, size, len(qlist), steps, flush=True)
        return
    orbcount = sum((343 * len(G) // n for n in orbit.values()))
    assert orbcount == labeled
    result = (labeled, len(orbit), tuple(sorted(collections.Counter(orbit.values()).items())), hashlib.sha256(''.join((format(x, 'x') + '\n' for x in sorted(orbit))).encode()).hexdigest())
    print('EQUALITY', v, *result, flush=True)
    return result
WITNESSES = [[16385, 268435456, 4398046511232, 2097152, 34359738369, 16384, 268435456], [5, 18432, 5, 140806207832064, 292057776128, 41943040, 18432], [5, 2148532224, 17592186044417, 2214592512, 17592186052608, 8589934848, 274878955520], [5, 268468224, 5, 536936448, 4294967304, 524352, 268468224], [268451842, 524352, 70403103916032, 4295229440, 65552, 549755813890, 137447342080], [268435984, 8796101410816, 281474978807808, 68719747072, 281483566645248, 2048, 274886295552], [16389, 17179869216, 4294967304, 1073872896, 268468224, 1310721, 0], [16450, 17716740096, 4398046519296, 2097408, 2267742732288, 1081345, 268435456]]
OPT = [10, 14, 14, 14, 15, 15, 14, 15]

def certify_direction(v, W, s):
    assert W and len(W) == 7
    reps = [(0, i, j // 7, j % 7) if v[0] else (i, j // 7, j % 7, 0) for i, w in enumerate(W) for j in bits(w)]
    C = {tuple(((x + t * a) % 7 for x, a in zip(p, v))) for p in reps for t in range(7)}
    assert len(C) == 7 * s
    near = {(x % 7, y % 7, z % 7, t % 7) for x, y, z, t in product((-1, 0, 1), repeat=4)}
    for x, y in combinations(C, 2):
        assert tuple(((i - j) % 7 for i, j in zip(x, y))) not in near
    return C

def main():
    if sys.flags.optimize:
        raise SystemExit('Run without -O; this proof uses assertions.')
    D = collections.Counter((std(v) for v in product(range(7), repeat=4) if any(v)))
    assert len(D) == 12 and sum(D.values()) == 2400
    D = {k: n // 6 for k, n in D.items()}
    assert sum(D.values()) == 400
    for v in D:
        inseparable = any((all((s * j % 7 in (0, 1, 6) for j in v)) for s in range(1, 7)))
        assert inseparable == (v not in V)
    for i, v in enumerate(V):
        certify_direction(v, WITNESSES[i], OPT[i])
        solve(i, OPT[i] + 1, False)
    if '--bounds-only' not in sys.argv:
        E = {4: (4410294, 1076, ((1, 1067), (2, 9)), '30c1f27b9ce38e5bd322f941125d13b96668a8f732ef3dadc7b04ef1d81a93f6'), 5: (2058, 1, ((2, 1),), 'ba7cf767331d4e63623ad4a8a5918d4500d21cf38eeebae4890626c377774b47'), 7: (26068, 21, ((1, 17), (2, 4)), 'bcd4a6863bd49c15b5d2dd0b4e1cab6736b8f54afe5569cd57bf37e2e9217689')}
        for i, t in E.items():
            assert solve(i, 15, True) == t
        assert sum((D[V[i]] * t[0] for i, t in E.items())) == 143697792
    print('PASS all four-coordinate witnesses, all twelve translation directions', flush=True)
if __name__ == '__main__':
    main()
