"""Grow a four-colour prefix, add a fifth class, then cover it twice."""

from collections import Counter
from itertools import combinations, permutations, product


def bits(w):
    while w:
        yield (w & -w).bit_length() - 1
        w &= w - 1


def full(rows):
    return [
        sum(
            1 << j
            for j in range(len(rows))
            if i != j and (a & rows[j]).bit_count() + (a >> j & 1) == 2
        )
        for i, a in enumerate(rows)
    ]


def prefix():
    # Normalize the first three matchings to the identity, then take the
    # remaining three up to simultaneous relabelling of all four classes.
    P = list(permutations(range(4)))
    conj = [[tuple(g[p[g.index(i)]] for i in range(4)) for p in P] for g in P]
    seen = set()
    for r in product(range(24), repeat=3):
        ops = tuple(P[j] for j in r)
        if ops in seen:
            continue
        seen.update(tuple(c[j] for j in r) for c in conj)
        A = [0] * 16
        for (i, j), f in zip(combinations(range(4), 2), [P[0]] * 3 + list(ops)):
            for u, v in enumerate(f):
                A[4 * i + u] |= 1 << (4 * j + v)
                A[4 * j + v] |= 1 << (4 * i + u)
        if all(
            (a & A[j]).bit_count() + (a >> j & 1) <= 2
            for i, a in enumerate(A)
            for j in range(i)
        ):
            yield A


words4 = list(product(*(range(4 * i, 4 * i + 4) for i in range(4))))


def plus(A):
    # Add the fifth class as four disjoint transversals partitioning 16 sites.
    sat = full(A)
    groups = [[] for _ in range(4)]
    for t in words4:
        x = sum(1 << i for i in t)
        if any(sat[i] & x for i in t):
            continue
        if any((a & x).bit_count() + (x >> i & 1) > 2 for i, a in enumerate(A)):
            continue
        groups[t[0]].append(x)
    g = set(groups[3])
    for a in groups[0]:
        for b in groups[1]:
            if b & a:
                continue
            for c in groups[2]:
                if c & (a | b):
                    continue
                d = 65535 ^ a ^ b ^ c
                if d in g:
                    M = A + [a, b, c, d]
                    for v in range(16, 20):
                        for i in bits(M[v]):
                            M[i] |= 1 << v
                    yield M


words = list(product(*(range(4 * i, 4 * i + 4) for i in range(5))))


def outside(A):
    # Each code is represented by its five selected vertices, and the old
    # selected edges pair some of the five vertices in its new neighbourhood.
    sat = full(A)
    tri = [sum((A[j] & a).bit_count() for j in bits(a)) // 2 for a in A]
    at = [set() for _ in A]
    link = []
    S = []
    for t in words:
        m = sum(1 << v for v in t)
        if any(sat[i] & m for i in t):
            continue
        matched = {i for i in t if A[i] & m}
        if any(not 1 <= tri[i] + int(i in matched) <= 2 for i in t):
            continue
        if any((a & m).bit_count() + (m >> i & 1) > 2 for i, a in enumerate(A)):
            continue
        for i in t:
            at[i].add(len(S))
        S.append(m)
        link.append(matched)
    if min(map(len, at)) < 2:
        return

    def possible(i, j):
        # If two words share p, they are its only two extra neighbours.
        # They can pay a remaining triangle only by being adjacent.
        d = S[i] & S[j]
        if d.bit_count() > 2:
            return False
        if not d:
            return True
        if d.bit_count() == 2:
            a, b = bits(d)
            if A[a] & A[b] or (A[a] >> b) & 1:
                return False
        for a in bits(d):
            used = tri[a] + int(a in link[i]) + int(a in link[j])
            if used == 2:
                continue
            if used != 1 or a in link[i] or a in link[j] or d.bit_count() != 1:
                return False
        return True

    allowed = [{j for j in range(len(S)) if i != j and possible(i, j)} for i in range(len(S))]

    def cover(rem, pool, sel):
        if len(sel) == 8:
            assert sum(rem) == 0
            yield [S[i] for i in sel]
            return
        _, v = min((len(pool & at[i]) - k, i) for i, k in enumerate(rem) if k)
        for q in combinations(sorted(pool & at[v]), rem[v]):
            if len(q) == 2 and q[0] not in allowed[q[1]]:
                continue
            todo = rem[:]
            nxt = pool.copy()
            for j in q:
                nxt.intersection_update(allowed[j])
                for x in bits(S[j]):
                    todo[x] -= 1
            if min(todo) < 0:
                continue
            for x, k in enumerate(todo):
                if not k:
                    nxt.difference_update(at[x])
            yield from cover(todo, nxt, sel + q)

    yield from cover([2] * 20, set(range(len(S))), ())


REF = [
    69904,
    139808,
    279616,
    559232,
    270593,
    528898,
    165892,
    82952,
    147473,
    98338,
    528516,
    270408,
    263201,
    526354,
    131460,
    66120,
    33409,
    16706,
    6164,
    9256,
    74114,
    74772,
    135745,
    137256,
    280706,
    295204,
    541208,
    558145,
]


def aligned():
    # Enumerate every rooted class and its labelling. The other class labels
    # are forced by the matching convention of the enumeration.
    for perm in permutations(range(5)):
        for initial in permutations(range(4)):
            p = [4 * perm[0] + j for j in initial]
            for g in perm[1:]:
                p.extend(next(bits(REF[j] & (15 << (4 * g)))) for j in p[:4])
            inverse = [p.index(i) for i in range(20)]

            def relabel(m, inverse=inverse):
                return sum(1 << inverse[i] for i in bits(m))

            yield tuple(relabel(REF[i]) for i in p) + tuple(
                sorted(relabel(m) for m in REF[20:])
            )


def admissible(a):
    return all(
        (a[i] & a[j]).bit_count() + (a[i] >> j & 1) <= 2
        for i, j in combinations(range(len(a)), 2)
    )


def positive():
    a = REF.copy()
    for j in range(20, 28):
        for i in bits(a[j]):
            a[i] |= 1 << j

    def add(a, i, j):
        z = a.copy()
        z[i] |= 1 << j
        z[j] |= 1 << i
        return z

    extra = [
        e
        for e in combinations(range(20, 28), 2)
        if not (a[e[0]] & a[e[1]]) and admissible(add(a, *e))
    ]
    assert extra == [(21, 23), (24, 27)]
    for k in range(3):
        for es in combinations(extra, k):
            c = a
            for e in es:
                c = add(c, *e)
            if admissible(c):
                yield c, es


def schur(a):
    # Lower triangle, symmetric fraction-free elimination with zero pivots.
    n = len(a)
    w = [row[:] for row in a]
    d = 1
    for k in range(n):
        t = w[k][k]
        if t < 0:
            return False
        if not t:
            if any(w[i][k] for i in range(k + 1, n)):
                return False
            continue
        for i in range(k + 1, n):
            for j in range(k + 1, i + 1):
                v = t * w[i][j] - w[i][k] * w[j][k]
                x, r = divmod(v, d)
                assert not r
                w[i][j] = x
        d = t
    return True


def block(a, groups, match):
    # Local label j on the opposite side is the unique non-neighbour of
    # positive j within that class. Only complete matchings are supplied.
    s = a.copy()
    for g in groups:
        for j in range(4):
            s.append((15 ^ (1 << j)) << (4 * g))
    for i, j in combinations(range(len(groups)), 2):
        for u, v in enumerate(match[groups[i], groups[j]]):
            s[28 + 4 * j + v] |= 1 << (28 + 4 * i + u)
    d = [
        [1 + 27 * (i == j) - 9 * (m >> j & 1) for j in range(i + 1)] for i, m in enumerate(s)
    ]
    return schur(d)


def last(a):
    s = [0, 2, 4, 1]
    domains = {}
    for g in s:
        if not block(a, (g,), {}):
            return "one", g
    for e in combinations(sorted(s), 2):
        domains[e] = [p for p in permutations(range(4)) if block(a, e, {e: p})]
    # Adjoin each entire opposite class, checking all its earlier matchings.
    survivors = [{}]
    links = []
    for k, g in enumerate(s):
        if not k:
            continue
        group = sorted(s[: k + 1])
        add = [e for e in combinations(group, 2) if g in e]
        nxt = []
        for partial in survivors:
            for p in product(*(domains[e] for e in add)):
                match = partial | dict(zip(add, p))
                if block(a, group, match):
                    nxt.append(match)
        links.append(len(nxt))
        survivors = nxt
    return tuple(map(len, domains.values())), links


def forced(W):
    # Add exactly the edges among extras needed by the twenty triangle counts.
    c = list(W)
    for j in range(20, 28):
        for i in bits(c[j]):
            c[i] |= 1 << j
    for i in range(20):
        t = sum((c[j] & c[i]).bit_count() for j in bits(c[i])) // 2
        if t == 1:
            x, y = bits(c[i] & ~((1 << 20) - 1))
            c[x] |= 1 << y
            c[y] |= 1 << x
        elif t != 2:
            return False
    return admissible(c)


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O")
    labels = set(aligned())
    assert len(labels) == 720
    totals = Counter()
    for a in prefix():
        totals["four"] += 1
        for m in plus(a):
            totals["five"] += 1
            for s in outside(m):
                totals["covers"] += 1
                candidate = tuple(m) + tuple(sorted(s))
                if forced(candidate):
                    totals["survivors"] += 1
                    assert candidate in labels, candidate
    print(dict(totals), flush=True)
    assert totals == {"four": 219, "five": 43183, "covers": 192, "survivors": 72}
    final = []
    for m, edges in positive():
        outcome = last(m)
        print(edges, outcome, flush=True)
        final.append(outcome)
    assert final == [("one", 1)] * 3 + [((12, 2, 1, 6, 14, 2), [2, 3, 0])]
    print("PASS: no five mutually matched cubes")


if __name__ == "__main__":
    verify()
