#!/usr/bin/env python3
"""Exact finite tests of the weighted first-separator metric and cylinders."""

from fractions import Fraction
from itertools import combinations


def run():
    pairs = triples = arbitrary_sets = cylinders = endpoints = 0
    for p, q, M in ((13, 37, 8), (19, 43, 9), (31, 67, 10), (55, 89, 11)):
        cuts = {j: Fraction((j*p) % q, q) for j in range(1, M+1)}
        # Integer units; deliberately nonmonotone in orbit index.
        w = {j: (37*j*j + 19*p*j + 11) % 149 + 1 for j in cuts}
        angular_order = sorted(cuts, key=cuts.get)
        xs = [Fraction(0)] + [cuts[j] for j in angular_order] + [Fraction(1)]
        values = [0]
        for j in angular_order:
            values.append(values[-1]+w[j])
        jump_ends = {}
        for i, j in enumerate(angular_order):
            jump_ends[j] = (values[i], values[i+1])
        bits = {
            u: tuple(int(u >= jump_ends[j][1]) for j in range(1, M+1))
            for u in values
        }
        for j, (u, v) in jump_ends.items():
            assert bits[u][j-1] == 0 and bits[v][j-1] == 1
            assert sum(w[k+1]*b for k, b in enumerate(bits[u])) == u
            assert sum(w[k+1]*b for k, b in enumerate(bits[v])) == v
            endpoints += 1

        d = {}
        for u, v in combinations(values, 2):
            diff = [j for j in cuts if bits[u][j-1] != bits[v][j-1]]
            m = min(diff)
            assert v-u == sum(w[j] for j in diff)
            assert w[m] <= v-u <= sum(w[j] for j in cuts if j >= m)
            d[u, v] = Fraction(1, m)
            pairs += 1
        for u, v, z in combinations(values, 3):
            distances = sorted((d[u, v], d[u, z], d[v, z]))
            assert distances[-1] == distances[-2]
            triples += 1

        levels = {}
        for n in range(1, M+2):
            by_prefix = {}
            for u in values:
                by_prefix.setdefault(bits[u][:n-1], []).append(u)
            breaks = sorted([Fraction(0), Fraction(1)] + [cuts[j] for j in cuts if j<n])
            assert len(by_prefix) == n == len(breaks)-1
            for a, b in zip(breaks, breaks[1:]):
                inside = [i for i in range(len(values)) if a <= xs[i] < xs[i+1] <= b]
                group = [values[i] for i in inside]
                assert group == by_prefix[bits[group[0]][:n-1]]
                assert sum(xs[i+1] - xs[i] for i in inside) == b-a
                if len(group) > 1:
                    nxt = min(j for j in cuts if a < cuts[j] < b)
                    assert max(d[u, v] for u, v in combinations(group, 2)) == Fraction(1, nxt)
                cylinders += 1
            levels[n] = by_prefix

        # Arbitrary cover subsets, not only contiguous blocks of values.
        for k in range(2, len(values)+1):
            for subset in combinations(values, k):
                diameter = max(d[u, v] for u, v in combinations(subset, 2))
                m = diameter.denominator
                euclidean = max(subset)-min(subset)
                assert w[m] <= euclidean <= sum(w[j] for j in cuts if j>=m)
                container = levels[m][bits[subset[0]][:m-1]]
                assert set(subset) <= set(container)
                assert max(d[u, v] for u, v in combinations(container, 2)) == diameter
                arbitrary_sets += 1
    print("jump endpoints:", endpoints, "| pairs:", pairs, "| ultrametric triples:", triples)
    print("angular cylinders:", cylinders, "| arbitrary subset replacements:", arbitrary_sets)


if __name__ == "__main__":
    run()
