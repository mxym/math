"""Optional direct rational check of the final 114 templates."""

from collections import Counter
from itertools import combinations, permutations, product
from math import isqrt
from pathlib import Path

import numpy as np
from flint import fmpz_mat

perm = list(permutations(range(4)))
R = range(44)


def bits(x):
    while x:
        t = x & -x
        yield t.bit_length() - 1
        x -= t


def cols(g):
    spare = [
        sum(
            1 << j
            for j in R
            if j != i and (g[i] & g[j]).bit_count() + (g[i] >> j & 1) < 2
        )
        for i in R
    ]
    for a in product(*[range(28 + 4 * i, 32 + 4 * i) for i in range(4)]):
        m = sum(1 << j for j in a)
        if any(m & ~(spare[j] | 1 << j) for j in a):
            continue
        pool = 4095 << 16
        for j in a:
            pool &= spare[j]
        # choose exactly k extras
        for k in range(1, 6):
            for t in combinations(bits(pool), k):
                v = m + sum(1 << j for j in t)
                if any(v & ~(spare[j] | 1 << j) for j in t):
                    continue
                if any((v & (g[j] | 1 << j)).bit_count() > 2 for j in R):
                    continue
                yield v


def square(x):
    return x >= 0 and isqrt(x) ** 2 == x


def audit(row, report):
    _, r, d, *t = row.split()
    r, d = int(r), int(d)
    g = list(map(int, t[:28])) + [0] * 16
    for i in range(16):
        for j in range(i // 4 * 4, (i // 4 + 1) * 4):
            if i != j:
                g[i] += 1 << (28 + j)
                g[28 + j] += 1 << i
    for (i, j), p in zip(combinations(range(4), 2), map(int, t[28:])):
        for a, b in enumerate(perm[p]):
            u = 28 + 4 * i + a
            v = 28 + 4 * j + b
            g[u] += 1 << v
            g[v] += 1 << u
    A = np.array([[(v >> j) & 1 for j in R] for v in g], int)
    assert np.all(A == A.T)
    D = 1 + 27 * np.eye(44, dtype=int) - 9 * A
    T, _e, n = fmpz_mat(D.tolist()).rref()
    piv = [next(j for j in R if T[i, j]) for i in range(n)]
    assert n == r
    K = fmpz_mat(D[np.ix_(piv, piv)].tolist())
    assert K.det() == d * 9 ** (n - 1)
    B = K.inv() * (9 * d)
    assert all(x.denominator == 1 for x in B.entries())
    B = fmpz_mat([[int(x) for x in line] for line in B.tolist()])
    m = list(cols(g))
    C = np.array([[1 - 9 * (v >> i & 1) for i in R] for v in m], int)
    assert max(abs(int(x)) for x in B.entries()) < 2**52
    Z = C[:, piv] @ np.array(B.tolist(), np.int64)
    assert np.abs(Z).max() < 2**52
    ok = (Z @ D[piv, :] == 9 * d * C).all(axis=1)
    a = 9 * d * 28 - (C[:, piv] * Z).sum(axis=1)
    assert (a % 81 == 0).all()
    a = a // 81
    ok &= a >= 0
    if n == 43:
        ok &= np.array([square(int(t)) for t in a])
    V = [m[x] for x in np.where(ok)[0]]
    L = list(map(int, a[ok]))
    W = 9 * d - Z[ok] @ C[ok][:, piv].T
    assert (W % 81 == 0).all()
    W = W // 81
    assert np.all(W == W.T)
    N = len(V)
    check = list(map(int, report.split()))
    assert check[0] == N
    block = [
        sum(1 << i for i in R if (v & (g[i] | 1 << i)).bit_count() >= 2) for v in V
    ]
    pairs = [set() for _ in V]
    for i, j in combinations(range(N), 2):
        u, v = V[i], V[j]
        c = u & v
        if c.bit_count() > 2:
            continue
        if c.bit_count() == 2:
            x, y = bits(c)
            if g[x] & g[y] or g[x] >> y & 1:
                continue
        for h in [0, 1]:
            if h and (c.bit_count() == 2 or block[j] & u or block[i] & v):
                continue
            det = L[i] * L[j] - (int(W[i, j]) - h * d) ** 2
            if det < 0 or (r >= 43 and det) or (r == 42 and not square(det // d)):
                continue
            pairs[i].add(j)
            pairs[j].add(i)
            break
    cand = {i for i, p in enumerate(pairs) if len(p) >= 11}
    assert check[1:3] == [len(cand), max(map(len, pairs))]
    need = {i: 3 if i >= 28 else 1 + int(A[i, 16:28].sum()) for i in range(16, 44)}

    def rec(cand, q):
        if not q:
            return True
        if any(sum(V[t] >> i & 1 for t in cand) < a for i, a in q.items()):
            return False
        x = min(q, key=lambda i: sum(V[t] >> i & 1 for t in cand) / q[i])
        for t in cand.copy():
            if not (V[t] >> x & 1):
                continue
            cand.remove(t)
            if any(i not in q for i in bits(V[t])):
                continue
            w = {i: a - (V[t] >> i & 1) for i, a in q.items() if a > (V[t] >> i & 1)}
            if rec(pairs[t] & cand, w):
                return True
        return False

    assert not rec(cand, need)
    return r, len(m), N


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    c = Counter()
    lines = Path(__file__).with_name("terminal.txt").read_text().splitlines()
    assert len(lines) == 114
    for line in lines:
        parts = line.split()
        assert len(parts) == 41
        r, m, n = audit(" ".join(parts[:-4]), " ".join(parts[-4:]))
        c[r] += 1
        c["options"] += m
        c["kept"] += n
    print(c)
