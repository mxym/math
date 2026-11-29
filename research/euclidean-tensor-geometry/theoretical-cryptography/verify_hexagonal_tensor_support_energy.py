#!/usr/bin/env python3
"""Exact arithmetic checks for the fixed hexagonal support-energy theorem.

The paper proves the unbounded dimensional lower bound.  Enumeration here is
only of the five explicit coefficient quadratic forms, plus finite checks of
the one-line square identity and of the claimed support-slice equality rows.
"""
from fractions import Fraction as F
from itertools import product


def coefficient_lattice(s, tau):
    h = 1 << s
    wt = [i.bit_count() for i in range(h)]
    nu = F(3, 2)**s + h * tau
    delta = 1 - h / (4 * nu)
    assert delta > 0
    diag = [F(3, 4)**k for k in wt]
    above = [
        [(j, F(1, 2)**wt[j ^ i]) for j in range(i + 1, h) if i & j == i]
        for i in range(h)
    ]
    row_total = [F(3, 2)**(s-k) for k in wt]
    a = [0] * h
    counts = []
    t = 0
    while delta*t*t < 1:
        c = t / (2 * nu)
        assert 0 <= c < 1 and h < 36
        shift = [c * v for v in row_total]
        nodes = 0
        counterexamples = 0

        def visit(i, remaining, coord_sum, nz):
            nonlocal nodes, counterexamples
            nodes += 1
            if i < 0:
                if nz and tau * (coord_sum-h*c)**2 < remaining:
                    counterexamples += 1
                return
            known = sum(v * a[j] for j, v in above[i]) - shift[i]
            for ai in range(-5, 7):
                term = diag[i]*(ai + known)**2
                if term < remaining:
                    a[i] = ai
                    visit(i-1, remaining-term, coord_sum+ai, nz or ai != 0)

        visit(h-1, 1-delta*t*t, 0, t != 0)
        assert not counterexamples, (s, t, counterexamples)
        counts.append(nodes)
        t += 1
    return counts


def weight(m, r):
    return sum(1 << (m-i.bit_count()) for i in range(r))


def support_splits():
    rows = 0
    for m in range(1, 11):
        weights = [0]
        for i in range(1 << m):
            weights.append(weights[-1] + (1 << (m-i.bit_count())))
        for r in range(1, 1 + (1 << m)):
            h = 1 << (m-1)
            possibilities = [
                (weights[b]//2+weights[max(b,r-b)], b)
                for b in range(max(0, r-h), h+1)
            ]
            v = min(x for x, _ in possibilities)
            assert v == weights[r] == weight(m,r), (m,r)
            ties = [b for x, b in possibilities if x==v]
            if r & (r-1) == 0:
                expect = [b for b in sorted({0, r//2}) if b >= r-h]
                assert ties == expect, (m,r,ties)
            if m >= 2 and r == h+1:
                assert ties == sorted({1,h//2})
                assert v == 2*3**(m-1)+h
            rows += 1
    return rows


def bilinear_identity():
    # Direct matrix equality on the two-site basis of the line-sum kernel.
    # Tensoring this identity gives the exact signed corner formula.
    v = ((1, 0), (0, 1), (-1, -1))
    w = (1, -1)
    for i, j in product(range(2), repeat=2):
        assert sum(m * u[i] * u[j] for m, u in zip((2,2,-1), v)) == w[i]*w[j]
    # Integer gap at and after the first obstructed case.
    expected = []
    for s in range(5, 21):
        h = 1 << s
        gap = F(2,h)*(3+h*h//4-3**s)
        assert (gap == 1 if s == 5 else gap > 1)
        expected.append(gap)
    return expected[:3]


def main():
    expect = [
        [5, 2], [25, 8], [157, 34], [1101, 252, 4],
        [8899, 5134, 3602, 2264, 1377, 648, 253, 72, 69, 2],
    ]
    for s, check in enumerate(expect, 1):
        tau = F(1,64) if s == 5 else F(0)
        got = coefficient_lattice(s, tau)
        assert got == check, (s, got, check)
        print(f"PASS coefficient s={s}: exact nodes by t = {got}; energy =",
              2*3**s+(1 << s)+2*(1 << s)*tau)
    print("PASS support rows and first three minimum-support gaps:",
          support_splits(), *bilinear_identity())


if __name__ == "__main__":
    main()
