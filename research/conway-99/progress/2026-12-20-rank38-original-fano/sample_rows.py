"""Independent one-row controls. Python 3.10+, numpy and sympy. No search output needed."""
from itertools import combinations, product
from math import lcm
import numpy as np
from sympy import Matrix
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix


def old(mask):
    a = np.zeros((39, 39), dtype=np.int64)
    for p, n in product(range(1, 8), repeat=2):
        a[p - 1, n + 6] = (p & n).bit_count() % 2
    labels = [2, 2, 4, 4, 6, 6, 1, 3, 5, 7]
    pairs = [(0, 5), (1, 2), (3, 4)]
    for i, n in enumerate(labels):
        a[0, 29 + i] = a[6 + n, 29 + i] = 1
    for i, j in pairs:
        a[29 + i, 29 + j] = 1
    allowed = [(i, j) for i, j in combinations(range(10), 2)
               if labels[i] != labels[j] and (i, j) not in pairs]
    z = 14
    for b, (i, j) in enumerate(allowed):
        if mask & (1 << b):
            a[z, 29 + i] = a[z, 29 + j] = 1
            z += 1
    assert z == 29 and np.all(a[14:29, 29:].sum(0) == 3)
    return a + a.T


def physical(a):
    # Brute force all 6 * 45 * 455 contact masks with both old-neighbour tests.
    idx = [(8, p, *t, *u) for p in range(1, 7) for t in combinations(range(29, 39), 2)
           for u in combinations(range(14, 29), 3)]
    x = np.zeros((len(idx), 39), dtype=np.int8)
    x[np.arange(len(idx))[:, None], np.array(idx)] = 1
    bad = a @ a + a == 2
    np.fill_diagonal(bad, False)
    x = x[((x @ a + x) <= 2).all(1) & ((x @ bad * x).sum(1) == 0)]
    k = x[:, 29:31].sum(1)
    x = x[(k == 0) | ((k == 1) & (x[:, 3:5].sum(1) == 1))]
    # Real test on a principal basis chosen in reverse order. Work with 9M.
    c = Matrix(27 * np.eye(39, dtype=np.int64) + 1 - 9 * a)
    piv = [38 - i for i in c[:, ::-1].rref()[1]]
    b = c.extract(piv, piv).inv()
    scale = lcm(*(int(f.q) for f in b))
    num = np.array((b * scale).tolist(), dtype=object).astype(np.int64)
    v = 1 - 9 * x[:, piv].astype(np.int64)
    assert len(piv)**2 * 64 * int(np.max(np.abs(num))) + 28 * scale < 2**63
    return x[((v @ num) * v).sum(1) <= 28 * scale]


def sample(mask):
    a = old(mask)
    x = physical(a)
    g = np.zeros((40, 40), dtype=np.int64)
    g[:39, :39] = (3 * np.eye(39, dtype=np.int64) + 4 - a) % 7
    g[39, :7] = 1
    g[39, 7:14] = -1
    g[:, 39] = g[39, :]
    g[39, 39] = 2
    mat = DomainMatrix.from_Matrix(Matrix(g[:, ::-1])).convert_to(GF(7))
    piv = [39 - i for i in mat.rref()[1]]
    b = Matrix(g[np.ix_(piv, piv)])
    sign = 1 if int(b.det(method="domain-ge")) % 7 in (1, 2, 4) else -1
    w = np.column_stack((4 - x, np.zeros(len(x), dtype=np.int64)))
    y = w[:, piv] @ np.array(b.inv_mod(7), dtype=np.int64) % 7
    annihilates = ((y @ g[piv, :] - w) % 7 == 0).all(1)
    norm = -(y * w[:, piv]).sum(1) % 7
    if len(piv) == 37:
        values = [sign * i*i % 7 for i in range(7)]
        return sign, {1: sum(values.count(t) * int((annihilates & (norm == t)).sum())
                             for t in range(7))}
    assert len(piv) == 36
    values = [(i*i + sign * j*j) % 7 for i, j in product(range(7), repeat=2)]
    lifts = sum(values.count(t) * int((annihilates & (norm == t)).sum()) for t in range(7))
    if sign == 1:
        return sign, {2: lifts}
    # In the nonzero-radical case, annihilating rows have seven lifts of norm 0
    # and no other lift. Each other row fixes a nonzero pairing and has one lift.
    relations = np.zeros((40, 3), dtype=np.int64)
    relations[:7, 0], relations[7:14, 0] = 1, -1
    relations[:14, 1], relations[14:29, 1] = 4, 1
    relations[:39, 2], relations[0, 2] = a[0], 4
    assert not np.any(g @ relations % 7) and not np.any(w @ relations % 7)
    return sign, {3: lifts, 4: int((~annihilates).sum() + 7 * (annihilates & (norm == 0)).sum())}


if __name__ == "__main__":
    for index, mask, expected in [(0, 242856560, (-1, {1: 17974})),
                                  (54, 645804644, (1, {1: 17328})),
                                  (90, 652915300, (1, {2: 18084})),
                                  (2886, 8836919889, (-1, {3: 16213, 4: 16541}))]:
        observed = sample(mask)
        assert observed == expected, (index, observed, expected)
        print(index, "sign and lift counts", observed)
