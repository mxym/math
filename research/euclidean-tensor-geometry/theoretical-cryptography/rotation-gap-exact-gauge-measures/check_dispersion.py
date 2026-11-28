#!/usr/bin/env python3
"""Integer-arithmetic checks of circular blocks, translated gaps and two-depth covers."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from math import isqrt


def convergents(digits):
    p, q, P, Q = 0, 1, 1, 0
    out = [(p, q)]
    for a in digits:
        p, q, P, Q = a*p+P, a*q+Q, p, q
        out.append((p, q))
    return out


def points(p, Q, n):
    a = sorted((j*p) % Q for j in range(n))
    assert len(set(a)) == n and a[0] == 0
    return a + [Q]


def gaps(a):
    return [(s, t-s) for s, t in zip(a, a[1:])]


def block_formula():
    checked = extremes = 0
    for digits in ([1]*22, [2]*17, [2, 1, 3, 3, 1, 4]*3):
        conver = convergents(digits)
        p, Q = conver[-1]
        for k in range(3, 9):
            pp, qq = conver[k-1]
            pk, qk = conver[k]
            v = abs(qq*p-pp*Q)
            u = abs(qk*p-pk*Q)
            assert qk*v+qq*u == Q and qk >= 2
            for j in range(digits[k]):
                biggest = 0
                for r in range(qk):
                    n = (j+1)*qk+qq+r+1
                    actual = Counter(length for _, length in gaps(points(p, Q, n)))
                    expected = Counter()
                    for length, count in (
                        (u, j*qk+qq+r+1), (v-(j+1)*u, r+1), (v-j*u, qk-r-1),
                    ):
                        if count:
                            assert length>0
                            expected[length] += count
                    assert actual == expected
                    biggest = max(biggest, n*max(actual))
                    checked += 1
                ideal = ((j+2)*qk+qq)*(v-j*u)
                assert 0 <= ideal-biggest <= v
                extremes += 1
    return checked, extremes


def translated_gaps():
    translated = cases = 0
    for digits in ([1]*18, [2]*13, [2, 3, 1, 2]*4):
        p, Q = convergents(digits)[-1]
        for n in range(64, 257, 8):
            a = points(p, Q, n)
            start, length = max(gaps(a), key=lambda pair: pair[1])
            v = n//24
            small = points(p, Q, n-v)
            starts = sorted((start-j*p) % Q for j in range(v))
            seam = starts[0]+Q
            assert all(t-s >= length for s, t in zip(starts, starts[1:]+[seam]))
            for s in starts:
                assert s+length <= Q
                i = bisect_right(small, s)-1
                assert s+length <= small[i+1]
                translated += 1
            assert v*length >= Fraction(v*Q, n)
            cases += 1
    return cases, translated


def clustered_cover():
    entries = []
    for a in (41, 123, 312, 817, 2584):
        conver = convergents([2, 2, 3, a, 1, 2, 1, 1, 2])
        P, T = conver[-1]
        p, q = conver[3]
        _, Q = conver[4]
        n = isqrt(q*Q)
        # Multiply angular coordinates by T; maintain all endpoints exactly.
        coarse = points(P, T, n)
        fine = points(P, T, Q)
        groups = [
            sorted((j*P) % T for j in range(s, n, q))
            for s in range(q)
        ]
        intervals = []
        for gr in groups:
            if gr[-1]-gr[0] <= T//2:
                lo, hi = gr[0], gr[-1]
            else:
                assert gr[0] == 0
                lo, hi = gr[1], T
            intervals.append((lo, hi))
            assert Fraction(hi-lo, T) <= Fraction(2*n, q*Q)
        intervals.sort()
        assert all(b <= c for (_, b), (c, _) in zip(intervals, intervals[1:]))
        in_fine = sum(
            bisect_right(fine, hi)-bisect_right(fine, lo) for lo, hi in intervals
        )
        assert in_fine <= 4*n
        between = len(coarse)-1-sum(
            bisect_right(coarse, hi)-bisect_right(coarse, lo) for lo, hi in intervals
        )
        # A left-sided hull at angle zero is represented with right endpoint T.
        assert between == q
        assert min(length for _, length in gaps(fine)) > Fraction(T, q+Q)
        entries.append((q, n, Q, between, in_fine))
    return entries


if __name__ == "__main__":
    b, e = block_formula()
    c, s = translated_gaps()
    h = clustered_cover()
    print("three-gap blocks:", e, "| directly sorted depths:", b)
    print("translated test panels:", c, "| disjoint containing-gap tests:", s)
    print("two-depth hull panels (q, n, Q, coarse, fine):", h)
