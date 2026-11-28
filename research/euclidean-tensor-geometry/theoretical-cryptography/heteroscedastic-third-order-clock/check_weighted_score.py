#!/usr/bin/env python3
"""Exact finite checks of the heteroscedastic score and the conditional tilt."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def tr(a):
    return sum(a[j][j] for j in range(len(a)))


def mm(a, b):
    return [[dot(row, col) for col in zip(*b)] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(aa, bb)] for aa, bb in zip(a, b)]


def outer(x):
    return [[a*b for b in x] for a in x]


p = (F(3, 4), F(1, 4))
c = (F(1, 4), F(1))
sig = dot(p, c)
w = [a/sig for a in c]
D = sum(pj*v*v for pj, v in zip(p, w))
assert sig == F(7, 16) and D == F(76, 49)
assert D-1 == sum(pj*(v-1)**2 for pj, v in zip(p, w))

# A noncommuting PSD family averaging to I, including singular classes.
weights = (F(1, 4), F(1, 4), F(1, 2))
W = ([[1, 0], [0, 0]], [[1, 1], [1, 1]], [[1, F(-1, 2)], [F(-1, 2), F(3, 2)]])
assert mm(W[0], W[1]) != mm(W[1], W[0])
assert [[sum(pj*Q[i][j] for pj, Q in zip(weights, W)) for j in range(2)]
        for i in range(2)] == [[1, 0], [0, 1]]
Dw = sum(pj*tr(mm(Q, Q)) for pj, Q in zip(weights, W))
assert Dw-2 == sum(pj*sum((Q[i][j]-(i == j))**2 for i in range(2) for j in range(2))
                   for pj, Q in zip(weights, W))

rng = Random(343)
cross_panels = 0
for _ in range(275):
    th = [[F(rng.randrange(-6, 7), rng.randrange(1, 8)) for j in range(2)]
          for i in range(rng.randrange(1, 15))]
    mask = [rng.randrange(2) for _ in th]
    th = [x for x, use in zip(th, mask) if use]
    for Q in W:
        S = [[0,0],[0,0]]
        prefix = diag = naive = 0
        for i, x in enumerate(th):
            v = [dot(z, x) for z in Q]
            prefix += dot(v, [dot(z, v) for z in S])
            diag += dot(x, v)**2
            naive += sum(dot(y, v)**2 for y in th[:i])
            S = add(S, outer(x))
        assert 2*prefix+diag == tr(mm(mm(Q, S), mm(Q, S)))
        assert prefix == naive
        cross_panels += 1

# Auxiliary-tilt identity: total-sum tilt preserves the conditional law;
# adding a class-only tilt factors its moment times the exact hit ratio.
probs = (F(1, 4), F(2, 3), F(1, 2), F(3, 5), F(3, 4))
states = list(product((0, 1), repeat=len(probs)))
cls = [0, 2, 4]
base = [prod(pj if x else 1-pj for x, pj in zip(v, probs)) for v in states]
checks = 0
for total_mult, class_mult in product((F(2, 3), F(1), F(3, 2), F(2)), repeat=2):
    first = [p0*total_mult**sum(v) for v, p0 in zip(states, base)]
    norm_first = sum(first)
    second = [p1*class_mult**sum(v[j] for j in cls) for v, p1 in zip(states, first)]
    norm_second = sum(second)
    for target in range(len(probs)+1):
        space = [i for i, v in enumerate(states) if sum(v) == target]
        hit0 = sum(base[i] for i in space)
        hit1 = sum(first[i] for i in space)
        hit2 = sum(second[i] for i in space)
        obs0 = sum(base[i]*class_mult**sum(states[i][j] for j in cls) for i in space)
        assert obs0/hit0 == hit2/hit1
        assert obs0/hit0 == (norm_second/norm_first) * ((hit2/norm_second)/(hit1/norm_first))
        checks += 1
print("heteroscedastic coefficients / weighted prefixes / tilt identities:", 2, cross_panels, checks)
