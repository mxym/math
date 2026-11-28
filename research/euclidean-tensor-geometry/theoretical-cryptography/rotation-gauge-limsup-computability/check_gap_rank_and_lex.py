"""Exact finite checks of width labels, order coding, and toy events."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def geometric_staircase(alpha, m):
    cuts = sorted((j * alpha % 1, j) for j in range(1, m + 1))
    assert len({t for t, _ in cuts}) == m and cuts[0][0] > 0
    steps = [Q(0)]
    for _, j in cuts:
        steps.append(steps[-1] + Q(1, 2**j))
    return steps


def check_gap_rank():
    cases = labels = 0
    for den in range(3, 41):
        for num in range(1, den):
            if gcd(num, den) != 1:
                continue
            alpha = Q(num, den)
            for m in range(1, min(12, den - 1) + 1):
                steps = geometric_staircase(alpha, m)
                gap_labels = []
                for width in (r - l for l, r in zip(steps, steps[1:])):
                    assert width.numerator == 1
                    base = width.denominator
                    assert base & (base - 1) == 0
                    gap_labels.append(base.bit_length() - 1)
                    labels += 1
                assert sorted(gap_labels) == list(range(1, m + 1))
                assert gap_labels.index(1) == m * alpha // 1
                assert all((j * alpha % 1 < alpha) ==
                           (j * alpha // 1 > (j - 1) * alpha // 1)
                           for j in range(1, m + 1))
                cases += 1
    return cases, labels


def encode(w, tail):
    for i, bit in reversed(list(enumerate(w, 1))):
        digit = 2 - bit if i % 2 else 1 + bit
        tail = 1 / (digit + tail)
    return tail


def check_lex():
    cases = 0
    for m in range(1, 11):
        previous = Q(0)
        for w in product((0, 1), repeat=m):
            endpoints = (encode(w, Q(1, 3)), encode(w, Q(3, 4)))
            assert previous < min(endpoints)
            previous = max(endpoints)
            cases += 1
    # Adjacent dyadic encodings are separated by the CF code, not by B.
    a = (0,) + (1,) * 14
    b = (1,) + (0,) * 14
    assert encode(a, Q(2, 3)) < encode(b, Q(1, 3))
    assert sum(Q(1, 2**i) for i in range(2, 16)) + Q(1, 2**15) == Q(1, 2)
    return cases


def check_events():
    # A synthetic source: indices 1,3,6 keep receiving tokens;
    # the other indices have known finite budgets. This is not an INF test.
    live = {1, 3, 6}
    budget = {2: 1, 4: 3, 5: 0, 7: 4, 8: 1, 9: 8}
    seen = set()
    tested = prefixes = 0
    for stage in range(1, 34):
        count = lambda e: (stage // (e % 3 + 1) if e in live
                           else min(budget.get(e, 0), stage))
        for m in range(1, min(stage, 9) + 1):
            for w in product((0, 1), repeat=m):
                if (m, w) in seen or any(b and count(i) < m
                                        for i, b in enumerate(w, 1)):
                    continue
                seen.add((m, w))
                tested += 1
                for k in range(1, m + 1):
                    if m > max((budget.get(e, 0) for e in range(1, k + 1)
                                if e not in live), default=0):
                        assert w[:k] <= tuple(int(e in live) for e in range(1, k + 1))
                        prefixes += 1
    for m in range(1, 10):
        for k in range(1, m + 1):
            witness = tuple(int(i <= k and i in live) for i in range(1, m + 1))
            assert (m, witness) in seen
    return tested, prefixes


if __name__ == "__main__":
    print("geometric gap ranks / width labels:", *check_gap_rank())
    print("alternating continued-fraction lex cylinders:", check_lex())
    print("synthetic events / stable prefix comparisons:", *check_events())
