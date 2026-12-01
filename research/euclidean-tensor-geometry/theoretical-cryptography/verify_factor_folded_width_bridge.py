#!/usr/bin/env python3
"""Independent finite arithmetic tests for the folded-phase bridge note."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, pi, sin
from random import Random


def subsets(seq):
    seq = tuple(seq)
    return (s for k in range(len(seq)+1) for s in combinations(seq, k))


def dot(x, z):
    return (x & z).bit_count() % 2


def degree_poly(vertices, weights, phase):
    p = [F(0)] * (len(vertices)+1)
    for opts in product(range(3), repeat=len(vertices)):
        active = [(j, a) for j, a in zip(vertices, opts) if a]
        w = F(1)
        for j, a in active:
            w *= weights[j][a-1]
        for (i, a), (j, b) in combinations(active, 2):
            w *= phase.get((i, j, a, b), 1)
        p[len(active)] += w
    return p


def log_series(p, kmax):
    p = p + [F(0)] * (kmax+1)
    c = [F(0)] * (kmax+1)
    assert p[0] == 1
    for k in range(1, kmax+1):
        c[k] = p[k] - sum((j*c[j]*p[k-j] for j in range(1, k)), F(0))/k
    return c


def connected(vertices, e):
    if not vertices:
        return False
    reach = {vertices[0]}
    while True:
        next_reach = reach.union(j for j in vertices for i in reach
                                 if tuple(sorted((i, j))) in e)
        if reach == next_reach:
            return len(reach) == len(vertices)
        reach = next_reach


def check_partition():
    rng = Random(93821)
    for _ in range(15):
        n, kmax = 7, 4
        edges = {(i, j) for i, j in combinations(range(n), 2)
                 if rng.random() < .27}
        weights = [[F(rng.randint(-4, 4), 1200) for _ in range(2)]
                   for j in range(n)]
        phase = {(i, j, a, b): rng.choice((-1, 1))
                 for i, j in edges for a, b in product((1, 2), repeat=2)}
        full = log_series(degree_poly(tuple(range(n)), weights, phase), kmax)
        cache = {t: log_series(degree_poly(t, weights, phase), kmax)
                 for t in subsets(range(n))}
        coeff = [F(0)]*(kmax+1)
        for d in subsets(range(n)):
            g = [sum((-1)**(len(d)-len(t))*cache[t][k] for t in subsets(d))
                 for k in range(kmax+1)]
            for k in range(kmax+1):
                if len(d) > k or not connected(d, edges):
                    assert g[k] == 0
                else:
                    coeff[k] += g[k]
        assert coeff == full
        # Real t = 2 stress trial with each one-body phase independently twisted.
        r = F(1, 4*(1+max(sum(i in e for e in edges) for i in range(n))))
        twisted = [[x*rng.choice((-1, 1)) for x in row] for row in weights]
        vals = {t: sum((2**j)*p for j, p in
                       enumerate(degree_poly(t, twisted, phase)))
                for t in subsets(range(n))}
        for t, val in vals.items():
            assert val != 0
            for i in t:
                assert abs(val/vals[tuple(j for j in t if j != i)]-1) <= r
    print("15 exact weighted-phase linked coefficients and deletion-ratio trials")


def gf_rank(rows):
    piv = {}
    for r in rows:
        while r:
            b = r.bit_length()
            if b in piv:
                r ^= piv[b]
            else:
                piv[b] = r
                break
    return len(piv)


def pack(bits):
    return sum(x << i for i, x in enumerate(bits))


def check_fold():
    rng = Random(979)
    for _ in range(60):
        n = 7
        axes = [(rng.randrange(256), rng.randrange(256)) for i in range(n)]
        word = list(reversed(axes)) + axes
        def phase(i, j):
            if i > j:
                i, j = j, i
            return dot(word[i][1], word[j][0])
        for I in subsets(range(n)):
            J = [j for j in range(n) if j not in I]
            Ri = [(n-1-i, n+i) for i in I]
            Cj = [(n-1-j, n+j) for j in J]
            cut = [pack(phase(i, j) for c in Cj for j in c)
                   for rr in Ri for i in rr]
            anti = [pack(dot(axes[i][1], axes[j][0]) ^
                         dot(axes[j][1], axes[i][0]) for j in J) for i in I]
            xor = [pack(phase(a, d)^phase(b, c) for c, d in Cj)
                   for a, b in Ri]
            assert xor == anti
            assert gf_rank(anti) <= 2*gf_rank(cut)
    print("60 random folded-axis words, all paired cuts and invariant quadrants")


def tiny_torus():
    l = 4
    edges = {tuple(sorted((l*i+j, l*((i+1)%l)+j)))
             for i, j in product(range(l), repeat=2)}
    edges |= {tuple(sorted((l*i+j, l*i+(j+1)%l)))
              for i, j in product(range(l), repeat=2)}
    edges = sorted(edges)
    q = [(pack(j == i for i, _ in edges),
          pack(j == i for _, i in edges)) for j in range(l*l)]
    for i, j in combinations(range(l*l), 2):
        assert dot(q[i][0], q[j][1]) == ((i, j) in edges)
        assert not dot(q[i][1], q[j][0])
    least = len(edges)
    for m in range(1 << (l*l)):
        if 3*m.bit_count() < l*l or 3*m.bit_count() > 2*l*l:
            continue
        cuts = sum(((m >> i) ^ (m >> j)) & 1 for i, j in edges)
        least = min(least, cuts)
    assert least == 8
    print("oriented Pauli labels and all balanced cuts of the 4-by-4 torus")


def check_cat_cycle():
    # Dense edge wavefunctions are used only as a small diagnostic of the
    # physical cat scalar and Trotter/variance formulas; the algorithm does not
    # evaluate the physical state. A cycle has degree 2 instead of the grid's 4.
    for m in (4, 6, 8, 10):
        edges = sorted({tuple(sorted((j, (j+1)%m))) for j in range(m)})
        labels = [(pack(j == b for a, b in edges),
                   pack(j == a for a, b in edges)) for j in range(m)]
        psi = [(cos(pi/8)**(m-x.bit_count()))*sin(pi/8)**x.bit_count()
               for x in range(1 << m)]
        def apply(label, v):
            x, z = label
            return [(-1)**dot(z, y ^ x)*v[y ^ x] for y in range(len(v))]
        def inner(w, v):
            return sum(x.conjugate()*y for x, y in zip(w, v))
        t = pi/(3*m)  # Each Q has mean 1/2.
        for active in (tuple(range(m)), tuple(range(0, m, 2)),
                       tuple(range(1, m, 2))):
            w = [psi[:], psi[:]]
            for j in active:
                for a, sign in enumerate((1, -1)):
                    w[a] = [cos(t)*u + sign*1j*sin(t)*v
                            for u, v in zip(w[a], apply(labels[j], w[a]))]
            for a in range(2):
                assert abs(inner(w[a], w[a])-1) < 1.e-11
            bias = inner(w[0], w[1]).real
            Hpsi = [sum(v) for v in zip(*(apply(labels[j], psi) for j in active))]
            mu = inner(psi, Hpsi)
            assert abs(mu - len(active)/2) < 1.e-11
            var = inner(Hpsi, Hpsi)-mu**2
            crossing = sum(i in active and j in active for i, j in edges)
            bnd = 2*t*t*(crossing + var)
            assert abs(bias-cos(2*t*mu)) <= bnd+1.e-11
    print("physical GHZ readout and Trotter/variance estimates, 4 small cycles")


if __name__ == "__main__":
    check_partition()
    check_fold()
    tiny_torus()
    check_cat_cycle()
