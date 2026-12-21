#!/usr/bin/env python3
"""Directed simplex bounds for the four-prime statistic in Theorem 50."""
from fractions import Fraction as Q
from math import factorial, prod
from collections import Counter

from finite import require
from check_multiplier_chen import log_bounds, upper_integral

DEN = 10**18
MESH = 240
# Eulerian numbers, indexed by the dimension of the slice and then D-1.
SLICE = {1: (1,), 2: (1, 1), 3: (1, 4, 1), 4: (1, 11, 11, 1)}


def bins(total, least, slots):
    if slots == 1:
        if total >= least:
            yield (total,)
        return
    for t in range(least, total // slots + 1):
        for tail in bins(total-t, t, slots-1):
            yield (t,) + tail


def distance(cell, d, m):
    # m times a lower bound for |J| on the whole sliced box.
    b = m
    slopes = [0]*len(cell)
    uncertain = 0
    for i, x in enumerate(cell):
        if 4*x < m:
            b -= m-4*x
            slopes[i] += 4
        for j in range(i):
            y = x+cell[j]
            if 4*(y+2) <= m:
                b += m-4*y
                slopes[i] -= 4
                slopes[j] -= 4
            elif 4*y < m:
                uncertain += m-4*y
    slopes.sort()
    lo = b + sum(slopes[:d])
    hi = b + sum(slopes[-d:]) + uncertain
    return max(0, lo, -hi)


def distribution(m):
    require(m % 20 == 0, "grid alignment")
    mass = Counter()
    for k in range(2, 6):
        for d in range(1, k):
            num = DEN*SLICE[k-1][d-1]*m*k**k
            for cell in bins(m-d, m//10, k):
                mult = prod(factorial(v) for v in Counter(cell).values())
                den = factorial(k-1)*mult*prod(k*t+d for t in cell)
                mass[distance(cell, d, m)] += num//den
    return {Q(h, m): Q(c, DEN) for h, c in mass.items()}


def dual(h, b, u):
    s = h*h
    if b*s <= u:
        return b*b*s
    return 2*b*u-u*u/s


def lower(data, b, u):
    upper = 4*(1 + upper_integral(lambda t: log_bounds(t-1)[1]/t,
                                  Q(2), Q(4), Q(2)))
    require(upper < Q(45, 8), upper)
    return 8*b-3*b*b-2*u*upper+sum(
        mass*dual(h, b, u) for h, mass in data.items())


if __name__ == "__main__":
    data = distribution(MESH)
    bound = lower(data, Q(27, 20), Q(1, 100))
    print("four-prime lower bound, rounded down", (bound*10**9).__floor__(), "/ 10^9")
    require(bound > Q(533475, 100000), bound)
