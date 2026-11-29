from fractions import Fraction as Q
from itertools import product
from random import Random


def rank(rows):
    work = [list(map(Q, r)) for r in rows]
    if not work:
        return 0
    r = 0
    for j in range(len(work[0])):
        i = next((k for k in range(r, len(work)) if work[k][j]), None)
        if i is None:
            continue
        work[r], work[i] = work[i], work[r]
        a = work[r]
        pivot = a[j]
        for k in range(r+1, len(work)):
            b = work[k]
            if b[j]:
                scale = b[j] / pivot
                work[k] = [x-scale*y for x, y in zip(b, a)]
        r += 1
        if r == len(work):
            break
    return r


def act(unit, row):
    a, n = unit
    m = len(a)
    x, y = row[:m], row[m:]
    return ([a[j]*x[j] for j in range(m)] +
            [a[j]*(y[j]+n[j]*x[j]) for j in range(m)])


def mul(a, b, m):
    return ([a[0][j]*b[0][j] for j in range(m)],
            [a[1][j]+b[1][j] for j in range(m)])


def pw(a, n):
    return ([v**n for v in a[0]], [e*n for e in a[1]])


def linear_combo(rng, rows, d):
    z = [Q(0)]*d
    for a in rows:
        c = Q(rng.randrange(-3, 4), rng.randrange(1, 4))
        z = [x+c*y for x, y in zip(z, a)]
    return z


rng = Random(389424)
panels = pair_coordinates = tests = hits = rejected_torus = rejected_nil = 0
for panel in range(85):
    m = rng.randrange(2, 7)
    groups = [[] for _ in range(rng.randrange(1, m+1))]
    for i in range(m):
        rng.choice(groups).append(i)
    groups = [G for G in groups if G]
    tangent = []
    U = []
    for G in groups:
        y = [Q(rng.randrange(-4, 5), 3) if j in G else Q(0) for j in range(m)]
        U.append([Q(j in G) for j in range(m)] + y)
        extra = [[Q(rng.randrange(-3, 4)) if j in G else Q(0) for j in range(m)]
                 for _ in range(rng.randrange(len(G)+1))]
        tangent.extend(extra)
        U.extend([[Q(0)]*m + x for x in extra])
    rU = rank(U)
    rt = rank(tangent)
    pairs = [(a, b) for G in groups for a in G for b in G if a != b]
    pair_coordinates += len(pairs)
    def unit():
        if rng.randrange(4) == 0:
            values = [Q(2)**rng.randrange(-2, 3) for _ in range(m)]
            for G in groups:
                for j in G:
                    values[j] = values[G[0]]
        else:
            values = [Q(rng.randrange(1, 6), rng.randrange(1, 6)) for _ in range(m)]
        if rng.randrange(4) == 0:
            nlog = linear_combo(rng, tangent, m)
        else:
            nlog = [Q(rng.randrange(-3, 4), rng.randrange(1, 4)) for _ in range(m)]
        return values, nlog
    A, B = unit(), unit()
    g0 = mul(pw(A, rng.randrange(-2, 3)), pw(B, rng.randrange(-2, 3)), m)
    V = [act(g0, x) for x in U]
    assert rank(V) == rU
    for n, l in product(range(-2, 3), repeat=2):
        g = mul(pw(A, n), pw(B, l), m)
        r = [a/b for a, b in zip(g[0], g0[0])]
        w = [a-b for a, b in zip(g[1], g0[1])]
        torus = all(r[a] == r[b] for a, b in pairs)
        nil = rank(tangent+[w]) == rt
        actual = rank(V+[act(g, x) for x in U]) == rU
        assert actual == (torus and nil)
        relative = mul(pw(g0, -1), g, m)
        assert actual == (rank(U+[act(relative, x) for x in U]) == rU)
        hits += actual
        tests += 1
        rejected_torus += not torus
        rejected_nil += torus and not nil
    panels += 1
print("Split dual-number panels / ordered pairs / signed exponent tests / hits:",
      panels, pair_coordinates, tests, hits)
print("Rejected by torus / rejected only by nil quotient:", rejected_torus, rejected_nil)
