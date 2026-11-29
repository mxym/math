#!/usr/bin/env python3
"""Exact finite checks for sparse-erasure-double-window.md; standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random


def weight(a, q, rho):
    return 1-rho if a == 0 else rho/(q-1)


def rank_mod(rows, q):
    rows = [list(row) for row in rows]
    pivots = 0
    for col in range(len(rows[0])):
        i = next((i for i in range(pivots, len(rows)) if rows[i][col] % q), None)
        if i is None:
            continue
        rows[pivots], rows[i] = rows[i], rows[pivots]
        inv = pow(rows[pivots][col], -1, q)
        rows[pivots] = [(x*inv) % q for x in rows[pivots]]
        for j in range(pivots+1, len(rows)):
            c = rows[j][col] % q
            rows[j] = [(a-c*b) % q for a, b in zip(rows[j], rows[pivots])]
        pivots += 1
        if pivots == len(rows):
            break
    return pivots


def verify_fourier():
    cases = 0
    for q in (2, 3, 4, 5, 7):
        for rho in (F(0), F(1, 9), F(2, 7), F(q-1, q)):
            law = [F(1)]+[F(0)]*(q-1)
            for s in range(1, 11):
                nxt = [F(0)]*q
                for a, b in product(range(q), repeat=2):
                    idx = a ^ b if q == 4 else (a+b) % q
                    nxt[idx] += law[a]*weight(b, q, rho)
                law = nxt
                gamma = 1-F(q, q-1)*rho
                v = (1+(q-1)*gamma**s)/q
                assert law[0] == v and sum(law) == 1
                assert all(w == (1-gamma**s)/q for w in law[1:])
                assert 0 <= v-(1-rho)**s <= comb(s, 2)*rho**2
                cases += 1
    return cases


def verify_relations():
    # Exhaust the expectation in (7), which upper-bounds failure probability.
    rho = F(2, 7)
    count = 0
    for q, k, m in ((2, 2, 4), (2, 3, 3), (3, 2, 3), (5, 2, 2)):
        computed = F(0)
        bad_prob = F(0)
        for vals in product(range(q), repeat=k*m):
            A = [vals[i*m:(i+1)*m] for i in range(k)]
            mass = prod(weight(a, q, rho) for a in vals)
            r = rank_mod(A, q)
            z = sum(not any(row) for row in A)
            v = 0
            for u in product(range(q), repeat=k):
                if all(sum(u[i]*A[i][j] for i in range(k)) % q == 0 for j in range(m)):
                    v += any(ui and any(row) for ui, row in zip(u, A))
            assert v == q**(k-r)-q**z
            computed += v*mass
            bad_prob += bool(v)*mass
            count += 1
        gamma = 1-F(q, q-1)*rho
        witness = sum(comb(k, s)*(q-1)**s*(((1+(q-1)*gamma**s)/q)**m
                        -(1-rho)**(m*s)) for s in range(1, k+1))
        assert computed == witness >= bad_prob > 0
    return count


def subsets(N):
    return [s for s in range(1 << N)]


def one_row_factor(masks, qs, n, rho, exclude_raw):
    # Evaluate directly over all row supports, and separately by all intersections.
    direct = F(0)
    for support in subsets(n):
        mass = rho**support.bit_count()*(1-rho)**(n-support.bit_count())
        row_value = prod(F(1,q) if not (support & mask) and (support or not exclude_raw)
                         else 1 for mask, q in zip(masks, qs))
        direct += row_value*mass
    coeffs = [1-F(1,q) for q in qs]
    indirect = F(1)
    for s in range(1, len(masks)+1):
        for js in combinations(range(len(masks)), s):
            union = 0
            for j in js:
                union |= masks[j]
            p = (1-rho)**union.bit_count()-((1-rho)**n if exclude_raw else 0)
            indirect += (-1)**s*prod(coeffs[j] for j in js)*p
    assert direct == indirect
    return direct


def verify_shared_support():
    r, n, k = 2, 3, 2
    qs = (2, 3)
    rho = F(3, 11)
    base = (1-rho)**n
    count = 0
    for masks in product(subsets(n), repeat=r):
        ex = one_row_factor(masks, qs, n, rho, True)
        all_rows = one_row_factor(masks, qs, n, rho, False)
        assert ex-all_rows == base*(1-F(1, prod(qs)))
        for copy in product(subsets(n), repeat=r):
            joint = one_row_factor(masks+copy, qs+qs, n, rho, True)
            # Tensor rows explicitly for a sample of mask pairs; same support in each replica.
            if sum(masks+copy) % 7 == 0:
                direct = F(0)
                for supports in product(subsets(n), repeat=k):
                    d = sum(x.bit_count() for x in supports)
                    mass = rho**d*(1-rho)**(n*k-d)
                    direct += mass*prod(F(1,q)**sum(bool(s) and not (s & m)
                                                   for s in supports)
                                        for m, q in zip(masks+copy, qs+qs))
                assert direct == joint**k
            count += 1
    return count


def verify_forward_affine():
    rng = Random(71796)
    count = 0
    for qs in ((2,), (3,), (2, 3), (3, 5)):
        for _ in range(60):
            k, n = 2, 3
            support = [[rng.randrange(2) for _ in range(n)] for _ in range(k)]
            expected_mass = F(1)
            distributions = []
            for q in qs:
                A = [[rng.randrange(1,q)*x for x in row] for row in support]
                free = [j for j in range(n) if rng.randrange(2)]
                fixed = [rng.randrange(q) for _ in range(n)]
                rank = rank_mod([[row[j] for j in free] for row in A], q)
                D = Counter()
                for vv in product(range(q), repeat=len(free)):
                    v = fixed[:]
                    for j, x in zip(free, vv):
                        v[j] = x
                    out = tuple(sum(a*b for a,b in zip(row,v)) % q for row in A)
                    D[out] += 1
                assert len(D) == q**rank
                assert set(D.values()) == {q**(len(free)-rank)}
                distributions.append([F(D[v], q**len(free))
                                     for v in product(range(q), repeat=k)])
                expected_mass *= F(1,q**(k-rank))
            full = prod(q**k for q in qs)
            distance = sum(abs(prod(v)-F(1,full)) for v in product(*distributions))/2
            assert distance == 1-expected_mass
            count += 1
    return count


if __name__ == "__main__":
    print("PASS: field character bands, relation systems, two-mask rows, affine TV =",
          verify_fourier(), verify_relations(), verify_shared_support(), verify_forward_affine())
