#!/usr/bin/env python3
"""Exact checks of CoupledRows.md and RowDifferences.md. No tensor oracles."""
from collections import Counter
from itertools import combinations, product, permutations
from math import gcd, lcm, prod

from check_mixed import TABLE, components, factors
from finite import odd_primes, require


def check_lcm_tensor(U, degree, b):
    K = [frozenset(I) for h in range(degree+1)
         for I in combinations(range(len(U)), h)]
    m = len(K)
    d = {I: lcm(*(U[i] for i in I)) for I in K}
    E = [[d[A] if A <= T else 0 for A in K] for T in K]
    require(all(E[i][j] == 0 for i in range(m) for j in range(i+1, m)),
            "triangular zeta matrix")
    require(prod(E[i][i] for i in range(m)) == prod(d.values()), "determinant")
    norm2 = 0
    for args in product(range(m), repeat=b):
        sets = [K[i] for i in args]
        union = frozenset().union(*sets)
        c = 0
        if union in d:
            c, rem = divmod(prod(d[I] for I in sets), d[union])
            require(rem == 0, "integral multiplication")
            if b == 2:
                require(c == gcd(*(d[I] for I in sets)), "gcd interaction")
        for T, row in zip(K, E):
            require(prod(row[i] for i in args) ==
                    (c*d[union] if c and union <= T else 0), "column product")
        norm2 += c*c
    require(norm2**m >= m**m * prod(d.values())**(2*(b-1)), "height slack")
    return m**b


def check_types():
    # Upper triangular legs followed by a lower triangular leg.
    words = 0
    for m, d, n in ((3, 3, 4), (2, 4, 4), (3, 4, 3)):
        support = [x for x in product(range(m), repeat=d) if max(x) <= x[-1]]
        observed = Counter()
        for word in product(support, repeat=n):
            words += 1
            # Test the necessary consequence of equality of all leg types.
            sums = [sum(column) for column in zip(*word)]
            if min(sums) == max(sums):
                require(all(min(x) == max(x) for x in word), "type projection")
                observed[tuple(sorted(x[-1] for x in word))] += 1
        expected = Counter(tuple(sorted(w)) for w in product(range(m), repeat=n))
        require(observed == expected, "type multiplicities")
    return words


def check_rectangle():
    # Finite orbit averages of valuation costs, with zero and repeated weights.
    r, s = 3, 4
    perms = list(product(permutations(range(r)), permutations(range(s))))
    total = 0
    for seed in range(1, 18):
        cost = [[(i*i+seed*j+2*i*j) % 7 for j in range(s)] for i in range(r)]
        count = [[(i+2*seed*j+1) % 5 for j in range(s)] for i in range(r)]
        outcomes = [sum(count[i][j]*cost[a[i]][b[j]]
                        for i in range(r) for j in range(s)) for a, b in perms]
        num = sum(map(sum, count))*sum(map(sum, cost))
        require(sum(outcomes)*r*s == len(outcomes)*num, "orbit mean")
        require(min(outcomes)*r*s <= num, "orbit minimum")
        total += len(outcomes)
    return total


def seed_and_residues(A):
    """For each pair store its common monomial and signed residual multiplicities."""
    pairs = list(combinations(range(len(A)), 2))
    G = {(i, j): [min(x, y) for x, y in zip(A[i], A[j])] for i, j in pairs}
    residues = {}
    for i, j in pairs:
        res = [(t, a-b) for t, (a, b) in enumerate(zip(A[i], A[j])) if a != b]
        require(res, "identical rows")
        if sum(u for _, u in res) == 0:
            residues[i, j] = res
    return G, residues


def propagate(A, steps, labels=None):
    """Max-min closure, then exact matching by threshold classes for each pivot."""
    k = len(A)
    G, residues = seed_and_residues(A)
    V = {e: list(g) for e, g in G.items()}
    for t in range(k):
        B = [[min(A[i][t], A[j][t]) if i != j else 0 for j in range(k)]
             for i in range(k)]
        for _ in range(steps):
            previous = [row.copy() for row in B]
            for h in range(k):
                for i in range(k):
                    if i == h or B[i][h] == 0:
                        continue
                    for j in range(i+1, k):
                        if j != h:
                            B[i][j] = B[j][i] = max(B[i][j], min(B[i][h], B[h][j]))
            levels = sorted({x for row in B for x in row if x > 0}, reverse=True)
            classes = {h: [min([i]+[j for j in range(k) if B[i][j] >= h])
                           for i in range(k)] for h in levels}
            for (i, j), res in residues.items():
                for h in levels:
                    if G[i, j][t]+h <= B[i][j]:
                        break
                    counts = Counter()
                    for a, mult in res:
                        counts[classes[h][a]] += mult
                    if not any(counts.values()):
                        B[i][j] = B[j][i] = G[i, j][t]+h
                        break
            if previous == B:
                break
        for i, j in V:
            V[i, j][t] = B[i][j]
    if labels is not None:
        for (i, j), v in V.items():
            divisor = prod(x**a for x, a in zip(labels, v))
            require((labels[i]-labels[j]) % (2*divisor) == 0, ("lift", i, j, v))
    return G, V


def factor_rows(N, labels):
    A = []
    for x in labels:
        a = []
        u = N-x
        for y in labels:
            count = 0
            while u % y == 0:
                u //= y
                count += 1
            a.append(count)
        require(u == 1, "factor closure in the given alphabet")
        A.append(a)
    return A


def controls():
    pairs = stronger = 0
    for N in TABLE:
        rows = {x: factors(N-x) for x in odd_primes(N-2) if gcd(N, x) == 1}
        groups = [C for C in components(rows) if len(C) > 1 and all(
            rows[x].keys() <= C and sum(rows[x].values()) >= 2 for x in C)]
        require(len(groups) == 1, "known component")
        C = sorted(groups[0])
        G, V = propagate(factor_rows(N, C), 10, C)
        pairs += len(V)
        stronger += sum(G[e] != V[e] for e in G)
    P = [3, 5, 7, 11, 13, 19, 23, 47]
    W = 25*prod(P)**58
    N = (W-1)//2
    C = P+[(W//(2*p+1)-1)//2 for p in P]
    G, V = propagate(factor_rows(N, C), 10, C)
    return pairs, stronger, len(V), sum(G[e] != V[e] for e in G)


def check_patterns():
    names = "ijabcdtqruvwz"
    rules = {"i": "qab", "j": "qcd", "a": "ru", "b": "rv", "c": "rw",
             "d": "rz", "t": "qr", "q": "it", "r": "ju", "u": "iv",
             "v": "jw", "w": "az", "z": "bt"}
    A = [[rules[i].count(j) for j in names] for i in names]
    require(len(list(components(rules))) == 1, "connected test signature")
    G, V = propagate(A, 1)
    dominates = lambda v, row: all(a >= b for a, b in zip(v, row))
    require(not any(dominates(v, row) for v in G.values() for row in A),
            "no initial row domination")
    require(dominates(V[0, 1], A[names.index("t")]), "two levels give qr")
    # A closed dependency cycle of two pairs. Each pass adds another q.
    names = "abijq"
    rules = {"a": "qi", "b": "qj", "i": "qb", "j": "qa", "q": "ab"}
    A = [[rules[i].count(j) for j in names] for i in names]
    for steps in range(1, 9):
        _, V = propagate(A, steps)
        require(V[0, 1][-1] >= steps+1, "feedback divisibility")


if __name__ == "__main__":
    count = sum(check_lcm_tensor([63, 75, 105, 165], d, b)
                for d in (1, 2, 3) for b in (2, 3))
    print(f"coupled coefficient tuples PASS {count}")
    print("triangular type words PASS", check_types())
    print("incidence permutations PASS", check_rectangle())
    print("prime pairs, strengthened, model pairs, strengthened", controls())
    check_patterns()
    print("two-level and cycle obstructions PASS")
