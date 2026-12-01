#!/usr/bin/env python3
"""Exact arithmetic checks for FactorApproximateCliffordWidth.md."""
from fractions import Fraction as F
from itertools import combinations


def sp(a, b, n):
    return (((a & (b >> n)) ^ ((a >> n) & b)).bit_count() & 1)


def family(n):
    # i^h X^x Z^z, including the physical parity first.
    P = [(0, (1 << n) - 1, 0)]
    for j in range(n):
        a = 1 << j
        P.extend([(a, a - 1, 0), (a, 2 * a - 1, 1)])
    return P


def lab(P, n):
    return P[0] | (P[1] << n)


def mul(P, Q):
    a, b, h = P
    c, d, g = Q
    return a ^ c, b ^ d, (h + g + 2 * ((b & c).bit_count() & 1)) % 4


def iph(P, h=1):
    return P[0], P[1], (P[2] + h) % 4


def gf2_rank(rows):
    span = {}
    for x in rows:
        while x and x.bit_length() in span:
            x ^= span[x.bit_length()]
        if x:
            span[x.bit_length()] = x
    return len(span)


def all_isotropic(n):
    # Enumerate by the full binary subspace, not a nominated generator chart.
    universe = range(1, 1 << (2 * n))
    current = {frozenset({0})}
    levels = [current]
    for r in range(n):
        following = set()
        for S in current:
            for p in universe:
                if p not in S and not any(sp(p, q, n) for q in S):
                    following.add(S | {p ^ q for q in S})
        levels.append(following)
        current = following
    return levels


def optimize_frames():
    trials = 0
    for n in (1, 2, 3, 4):
        P = family(n)
        labels = [lab(p, n) for p in P]
        assert all(sp(p, q, n) for p, q in combinations(labels, 2))
        for count in range(1, 2*n + 2):
            for sub in combinations(labels, count):
                assert gf2_rank([sum(sp(p, q, n) << j for j,q in enumerate(sub))
                                 for p in sub]) == 2 * (count//2)
        levels = all_isotropic(n)
        count_lag = 1
        for j in range(1, n+1):
            count_lag *= (1 << j) + 1
        assert len(levels[n]) == count_lag
        weights = [F((j+3)**2+1, (n+7)*5) for j in range(2*n+1)]
        # Use nonsymmetric signed weights, unlike the intended weighted-majority family.
        weights[0] = F(-24, 5)
        weights[2] = F(-1, 16)
        squares = [x*x for x in weights]
        for k in range(n+1):
            q = min(len(labels), 2*k+1)
            permitted = [
                [i for i, p in enumerate(labels) if not any(sp(p, x, n) for x in S)]
                for S in levels[n-k]
            ]
            assert max(map(len, permitted)) == q
            assert max(sum(squares[i] for i in keep) for keep in permitted) == sum(sorted(squares)[-q:])
            trials += len(permitted)
    print(f"{trials} exhaustive isotropic frames; optimal retained squared weights and Gram ranks verified")


# Exact coefficients a + b sqrt(2). All split angles are the written native T angle.
Z = (F(0), F(0))
INVROOT = (F(0), F(1, 2))


def sc(a):
    return F(a), F(0)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def times(a, b):
    return a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def power(a, d):
    v = sc(1)
    for _ in range(d):
        v = times(v, a)
    return v


def check_split_path(n):
    P = family(n)
    zeta, eta = F(24, 25), F(7, 25)
    assert zeta*zeta + eta*eta == 1
    current = {P[0]: sc(zeta), P[1]: sc(eta)}
    m, occupied = 2*n, 1
    while occupied < m:
        for i in range(1, occupied+1):
            p, q = P[i], P[i+occupied]
            Q = iph(mul(p, q))
            assert mul(Q, Q) == (0, 0, 0)
            assert iph(mul(Q, p)) == q
            assert iph(mul(Q, q), 3) == p
            assert all(mul(Q, R) == mul(R, Q) for R in P if R not in (p, q))
            assert q not in current
            current[p] = times(current[p], INVROOT)
            current[q] = current[p]
            norm_sq = Z
            for c in current.values():
                norm_sq = add(norm_sq, times(c, c))
            assert norm_sq == sc(1)
        occupied *= 2

    per_axis = times(sc(eta), power(INVROOT, m.bit_length()-1))
    assert current[P[0]] == sc(zeta)
    assert all(current[p] == per_axis for p in P[1:])
    assert times(per_axis, per_axis) == sc(eta*eta/m)
    for k in range(n+1):
        # Explicit cross-term cancellation in the unnormalized operator
        # square of the ideal omitted sum after retaining 2k tails and parity.
        residual = P[1+2*k:]
        # Group the two ordered products by their unsigned Pauli words;
        # the two third coordinates encode their opposite fourth-root phases.
        for i, r in enumerate(residual):
            assert mul(r, r) == (0, 0, 0)
            for s in residual[i+1:]:
                a, b = mul(r, s), mul(s, r)
                assert a[:2] == b[:2] and (a[2] - b[2]) % 4 == 2
        assert times(sc(len(residual)), times(per_axis, per_axis)) == sc(eta*eta*(1-F(k,n)))


if __name__ == "__main__":
    optimize_frames()
    for n in (1, 2, 4, 8, 16, 32):
        check_split_path(n)
    assert 1-F(17, 32)**2 > F(2, 3)
    print("exact native-angle split conservation, physical Pauli phases and residual squares through 32 qubits")
