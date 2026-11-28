"""Independent rank-test and finite automaton fixtures."""
from fractions import Fraction as F
from itertools import product
from math import lcm
from random import Random


def rank(columns, dim, p=None):
    a = [list(row) for row in zip(*columns)] if columns else []
    if not a:
        return 0
    a = [[(x % p if p else F(x)) for x in row] for row in a]
    j = 0
    for c in range(len(columns)):
        u = next((i for i in range(j, dim) if a[i][c]), None)
        if u is None:
            continue
        a[j], a[u] = a[u], a[j]
        base = a[j][c]
        a[j] = ([x*pow(base, -1, p) % p for x in a[j]] if p
                else [x/base for x in a[j]])
        for i in range(j+1, dim):
            coeff = a[i][c]
            a[i] = [(x-coeff*y) % p if p else x-coeff*y for x, y in zip(a[i], a[j])]
        j += 1
        if j == dim:
            break
    return j


def test_private():
    rng = Random(1206)
    lattice_checks = cap_checks = inhabited = 0
    for p, k in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3)):
        vecs = list(product(range(p), repeat=k))
        # The definition is verified by exhaustive box coefficients over
        # the base field, without using the rank formula as the oracle.
        for _ in range(76):
            t = rng.randint(1, 4)
            v = rng.randrange(t+1)
            cols = [rng.choice(vecs) for _ in range(t)]
            direct = not any(any(w[v:]) and
                             all(sum(x*col[i] for x, col in zip(w, cols)) % p == 0
                                 for i in range(k))
                             for w in product(range(p), repeat=t))
            assert direct == (rank(cols, k, p)-rank(cols[:v], k, p) == t-v)
            lattice_checks += 1
        for _ in range(31):
            r = rng.randint(0, k)
            cols = [rng.choice(vecs) for _ in range(rng.randint(0, k+1))]
            seen = {tuple(sum(x*col[i] for x, col in zip(w, cols)) % p for i in range(k))
                    for w in product(range(p), repeat=len(cols))}
            q = k-r
            # Build possible quotient-independent private-axis lists by
            # enlarging their span exactly one dimension at each step.
            for _ in range(q):
                x = next((x for x in vecs if x not in seen), None)
                if x is None:
                    seen = None
                    break
                seen = {tuple((a+u*b) % p for a, b in zip(s, x))
                        for s in seen for u in range(p)}
            assert (seen is not None) == (rank(cols, k, p) <= r)
            cap_checks += 1
            inhabited += seen is not None
    return lattice_checks, cap_checks, inhabited


def test_arithmetic():
    rng = Random(589)
    samples = {F(i, j) for i in range(-3, 4) for j in range(1, 5)}
    counts = [0, 0]
    for x, y in product(sorted(samples), repeat=2):
        zs = {x*y, x+y, F(rng.randint(-5, 5), rng.randint(1, 6))}
        for z in zs:
            for k in (2, 3, 5):
                zero = (F(0),)*(k-2)
                # A shared denominator simultaneously clears the anchors
                # and all columns, and cannot alter rank or kernel.
                a = (x, F(1))+zero
                b = (z, y)+zero
                d = lcm(*(x.denominator for x in a+b))
                assert (rank((tuple(d*t for t in a), tuple(d*t for t in b)), k) <= 1) == (z == x*y)
                a = (z-x-y, F(0))+zero
                assert (rank((a,), k) == 0) == (z == x+y)
                counts[0] += 1
        for k in (2, 3):
            tail = (F(0),)*(k-2)
            assert (rank(((F(1), F(1))+tail, (x, y)+tail), k) <= 1) == (x == y)
            counts[1] += 1
    return counts


def paths(edges, word, initial, accepting):
    pending = [(initial, ())]
    for a in word:
        pending = [(t, run+(i,)) for s0, run in pending
                   for i, (s, b, t) in enumerate(edges) if s == s0 and b == a]
    return [r for s, r in pending if s in accepting]


def test_automata():
    edges = [(0, "a", 0), (0, "a", 1), (1, "a", 2),
             (1, "b", 1), (2, "b", 1)]
    ws = [(w, paths(edges, w, 0, {2})) for n in range(12)
          for w in product("ab", repeat=n)]
    double = [w for w, rs in ws if len(rs) == 2]
    assert all(len(rs) <= 2 for _, rs in ws)
    assert len(paths(edges, "aaba", 0, {2})) == 2
    for w in double:
        u, v = paths(edges, w, 0, {2})
        assert u.count(1) == v.count(1) == 1
        assert abs(u.count(4)-v.count(4)) == 1

    components = [((2, -1), [(3, 0), (-3, 2)]), ((1, 5), [(0, -2)]),
                  ((-7, 3), [])]
    edges, values, finals = [], [], set()
    expected = {}
    for j, (a, periods) in enumerate(components):
        p, q = 2*j+1, 2*j+2
        finals.update((p, q))
        marker = ("m", j)
        edges.extend(((0, marker, p), (0, marker, q)))
        values.extend((a, (0, 0)))
        letters = [("s", j, i) for i in range(len(periods))]
        for x, b in zip(letters, periods):
            edges.extend(((p, x, p), (q, x, q)))
            values.extend((b, (0, 0)))
        for n in range(8):
            for suffix in product(letters, repeat=n):
                expected[(marker,)+suffix] = tuple(a[i]+sum(periods[x[2]][i] for x in suffix)
                                                   for i in range(2))

    differences = set()
    for word, wanted in expected.items():
        u, v = paths(edges, word, 0, finals)
        def add(path):
            return tuple(sum(values[e][i] for e in path) for i in range(2))
        a, b = add(u), add(v)
        dif = tuple(x-y for x, y in zip(a, b))
        assert {dif, tuple(-x for x in dif)} == {wanted, tuple(-x for x in wanted)}
        differences.add(dif)
    return len(ws), len(double), len(expected), len(differences)


if __name__ == "__main__":
    print("kernel containment/private-axis caps/feasible caps:", *test_private())
    print("rational multiplication-addition/equal-coordinate checks:", *test_arithmetic())
    print("ordinary words/double runs/featured words/distinct plus differences:", *test_automata())
