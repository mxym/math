"""Enumerate the signed and B contact data at residual norm 18. Standard library only."""

from collections import Counter
from itertools import combinations, permutations, product

V = tuple(range(1, 8))
P = (1, 2)


def F(i, j):
    return (i & j).bit_count() & 1


def maps():
    for a, b, c in permutations(V, 3):
        if a ^ b == c:
            continue
        f = tuple(
            (a * (i & 1)) ^ (b * ((i >> 1) & 1)) ^ (c * ((i >> 2) & 1))
            for i in range(8)
        )
        g = tuple(
            next(j for j in range(8) if all(F(i, k) == F(j, f[k]) for k in V))
            for i in range(8)
        )
        yield f, g


def transform(f, S):
    return tuple(sorted(f[i] for i in S))


def reps(e):
    M = list(maps())
    assert len(M) == 168
    orbits = {}
    for Y in combinations(V, 2):
        if sum(F(p, n) for p in P for n in Y) != e:
            continue
        if any((P, Y) in A for A in orbits.values()):
            continue
        orbits[Y] = {
            (transform(f, P0), transform(g, N0))
            for f, g in M
            for P0, N0 in [(P, Y), (Y, P)]
        }
    for X, Y in product(combinations(V, 2), repeat=2):
        if sum(F(p, n) for p in X for n in Y) == e:
            assert sum((X, Y) in A for A in orbits.values()) == 1
    for N in orbits:
        stab = [
            (f, g, s)
            for f, g in M
            for s, (X, Y) in enumerate(((P, N), (N, P)))
            if transform(f, X) == P and transform(g, Y) == N
        ]
        yield N, stab


def canonical(stab, u, v):
    for f, g, s in stab:

        def t(x, f=f, g=g, s=s):
            return f[x[s]], g[x[1 - s]], x[2]

        if tuple(sorted([t(u), t(v)])) < (u, v):
            return False
    return True


def rows(S, T, labs):
    k = tuple(sum(F(i, j) for j in T) for i in V)
    w = tuple(3 * (i in S) + k[i - 1] - 1 + labs.count(i) for i in V)
    o = tuple(8 - 2 * (i in S) - w[i - 1] - labs.count(i) for i in V)
    if min(w + o) < 0:
        return None
    return k, w


def generate(e=2):
    for N, stab in reps(e):
        options = list(product(V, V, range(4)))
        for i, u in enumerate(options):
            for v in options[i:]:
                p, n, l = u
                q, m, r = v
                if l + r < 3 or (p == q and n == m and F(p, n)):
                    continue
                Dp = rows(P, N, (p, q))
                Dn = rows(N, P, (n, m))
                if not Dp or not Dn or not canonical(stab, u, v):
                    continue
                kp, wp = Dp
                kn, wn = Dn
                a = (int(p in P) + (n in N), int(q in P) + (m in N))
                d = (l - a[0] - 2, r - a[1] - 2)
                E = 13 - 5 * e - sum(x * (x - 1) // 2 for x in d)
                if E < 0:
                    continue
                vals = tuple(
                    -8 + 14 * d[j] - 4 * a[j] - 6 * (kp[z - 1] + kn[t - 1])
                    for j, (z, t, _) in enumerate((u, v))
                )
                sigma = 90 - 24 * e
                diag = tuple(
                    sigma * (36 - 6 * F(z, t)) - vals[j] ** 2
                    for j, (z, t, _) in enumerate((u, v))
                )
                if min(diag) < 0:
                    continue
                for c, b in product(range(min(3 - l, 3 - r) + 1), range(2)):
                    t = l + r - 3 + c
                    h = int(p == q) + (n == m)
                    if t + h + b > 2:
                        continue
                    w = (5 - l + a[0] + b, 5 - r + a[1] + b)
                    if max(w) + b > 5:
                        continue
                    off = (
                        sigma * (12 - 7 * t - 9 * h - 3 * (F(p, m) + F(q, n)) - 21 * b)
                        - vals[0] * vals[1]
                    )
                    if off * off > diag[0] * diag[1]:
                        continue
                    yield (P, N, (p, n), (q, m), (l, r, c), b, e, *w, wp, wn, d, E)


def write():
    sig = sorted(generate(), key=lambda s: (s[1], sum(s[4][:2]), s))
    with open("signatures.txt", "w") as f:
        for i, s in enumerate(sig):
            print(
                i,
                s[6],
                *s[1],
                *s[2],
                *s[3],
                *s[4],
                s[5],
                *s[7:9],
                *s[9],
                *s[10],
                *s[11],
                s[12],
                file=f,
            )
    print(len(sig), Counter((s[1], sum(s[4][:2])) for s in sig))


if __name__ == "__main__":
    write()
