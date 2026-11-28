#!/usr/bin/env python3
"""Check floor jumps, cylinder diameters, and adaptive cuts over Q."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd


@lru_cache(maxsize=None)
def right_value(a, t):
    p, q = t.numerator, t.denominator
    # m = k*q + r, 1 <= r <= q, floor(m*t) = kp + floor(r*t).
    a_q = a**q
    rp_sum = sum(a**(r - 1) * ((r*p)//q) for r in range(1, q + 1))
    block = (1 - a_q) / (1 - a)
    floor_series = rp_sum/(1 - a_q) + p*block*a_q/(1 - a_q)**2
    return 1 - a + (1 - a)**2 * floor_series


def left_value(a, t):
    q = t.denominator
    # For m divisible by q the left floor differs by exactly one.
    return right_value(a, t) - (1 - a)**2 * a**(q - 1)/(1 - a**q)


def farey(n):
    return sorted({F(p, q) for q in range(1, n+1)
                   for p in range(q+1) if gcd(p, q) == 1})


def check_farey():
    contractions = [F(1, 3), F(2, 3), F(4, 5)]
    cells = coefficient_checks = width_checks = 0
    for n in range(1, 38):
        nodes = farey(n)
        assert sum(y-x for x, y in zip(nodes, nodes[1:])) == 1
        for x, y in zip(nodes, nodes[1:]):
            b, d = x.denominator, y.denominator
            assert y.numerator*b - x.numerator*d == 1
            assert b+d > n and y-x == F(1, b*d)
            for m in range(1, 2*(b+d) + 1):
                actual = (m*y.numerator-1)//d - (m*x.numerator)//b
                via_basis = sum((m-R*b) > 0 and (m-R*b) % d == 0
                                for R in range(1, m//b + 1))
                assert actual == via_basis
                coefficient_checks += 1
            for a in contractions:
                width = left_value(a, y) - right_value(a, x)
                assert width == (1-a)**2 * a**(b+d-1)/((1-a**b)*(1-a**d))
                assert 0 < width <= a**(b+d-1)
                width_checks += 1
            cells += 1
    assert all(left_value(a, F(1)) == 1 and right_value(a, F(0)) == 1-a
               for a in contractions)
    print(f"Farey cells={cells}; floor counts={coefficient_checks}; exact widths={width_checks}")


def check_stopping():
    accepted = panels = hit = 0
    for n0 in (5, 11, 20, 30):
        for ratio in (2, 3, 5, 7):
            maxsum = 105
            todo = [(F(0), F(1))]
            selected = []
            while todo:
                x, y = todo.pop()
                b, d = x.denominator, y.denominator
                if b+d > maxsum:
                    continue
                if b+d >= n0 and max(b, d) >= ratio*min(b, d):
                    selected.append((x, y))
                    continue
                z = F(x.numerator+y.numerator, b+d)
                todo.extend([(x, z), (z, y)])
            selected.sort()
            assert all(y <= u for (_, y), (u, _) in zip(selected, selected[1:]))
            length = sum(y-x for x, y in selected)
            cost = sum(F(1, (x.denominator+y.denominator)**2)
                       for x, y in selected)
            assert 0 < cost <= length/ratio <= F(1, ratio)
            # Independent membership: any eligible cell at a capped Farey
            # order that contains its own mediant is stopped no later.
            probes = set()
            for n in range(1, maxsum):
                nodes = farey(n)
                for x, y in zip(nodes, nodes[1:]):
                    b, d = x.denominator, y.denominator
                    if n0 <= b+d <= maxsum and max(b, d) >= ratio*min(b, d):
                        probes.add(F(x.numerator+y.numerator, b+d))
            probes = sorted(probes)
            i = 0
            for probe in probes:
                while i < len(selected) and selected[i][1] <= probe:
                    i += 1
                assert i < len(selected) and selected[i][0] < probe < selected[i][1]
                hit += 1
            accepted += len(selected)
            panels += 1
    print(f"stopping panels={panels}; selected cells={accepted}; covered probes={hit}")


if __name__ == "__main__":
    check_farey()
    check_stopping()
