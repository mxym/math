"""Mandatory columns over F_7 for the order-47 Gram of two Fano stars."""

from collections import defaultdict
from itertools import combinations, product


def kernel(adj):
    # The matrix is D=27I-9A+J, a nonzero scalar multiple of the old Gram.
    n = len(adj)
    a = [
        [(1 + 27 * (i == j) - 9 * (adj[i] >> j & 1)) % 7 for j in range(n)]
        for i in range(n)
    ]
    pivots = []
    for j in range(n):
        i = len(pivots)
        k = next((k for k in range(i, n) if a[k][j]), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        scale = pow(a[i][j], -1, 7)
        a[i] = [scale * t % 7 for t in a[i]]
        for k in range(n):
            if i != k and a[k][j]:
                c = a[k][j]
                a[k] = [(x - c * y) % 7 for x, y in zip(a[k], a[i])]
        pivots.append(j)
    basis = []
    for j in range(n):
        if j not in pivots:
            f = [0] * n
            f[j] = 1
            for i, p in enumerate(pivots):
                f[p] = -a[i][j] % 7
            basis.append(f)
    return len(pivots), basis


def counts(adj, q, n, basis, triples):
    # The two mandatory star contacts can coincide at 29 or 30.
    choices = [(29,), (30,)] + list(product(range(31, 39), range(39, 47)))
    before = after = 0
    for star in choices:
        head = (q - 1, 6 + n, *star)
        need = tuple((4 * sum(f) - sum(f[j] for j in head)) % 7 for f in basis)
        for triple in triples.get(need, ()):
            before += 1
            support = head + triple
            m = sum(1 << j for j in support)
            if any((adj[j] & m).bit_count() + (m >> j & 1) > 2 for j in range(47)):
                continue
            if any(
                (adj[i] & adj[j]).bit_count() + (adj[i] >> j & 1) >= 2
                for i, j in combinations(support, 2)
            ):
                continue
            after += 1
    return before, after


def shortage(adj):
    rank, basis = kernel(adj)
    if rank > 38:
        return ("rank7", rank)
    # A column outside the span of a symmetric block adds at least two ranks.
    if rank < 37:
        return None
    triples = defaultdict(list)
    for triple in combinations(range(14, 29), 3):
        sig = tuple(sum(f[j] for j in triple) % 7 for f in basis)
        triples[sig].append(triple)
    for q, n in product((2, 3, 6, 7), (1, 3, 5, 7)):
        need = 2 - (q & n).bit_count() % 2
        before, after = counts(adj, q, n, basis, triples)
        if after < need:
            return ("span", rank, q, n, need, before, after)
    return None
