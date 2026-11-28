#!/usr/bin/env python3
"""Independent graded ranks and exact small positive-time support counts."""
from fractions import Fraction as F


def rank(cols):
    piv = {}
    for col in cols:
        x = list(map(F, col))
        for k in range(len(x)):
            if x[k] == 0:
                continue
            if k not in piv:
                a = x[k]
                piv[k] = [z/a for z in x]
                break
            a = x[k]
            x = [u-a*v for u, v in zip(x, piv[k])]
    return len(piv)


def power(T, m, v):
    for _ in range(m):
        v = T(v)
    return v


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))


def graded(T, B, M, ws):
    # Form full orbit span from an ordinary Krylov array, independently of the period.
    d = len(B[0])
    all_v = [power(T, j, b) for j in range(d) for b in B]
    levels = [rank(all_v)]
    span_generators = [power(T, c, b) for c in range(M) for b in B]
    while levels[-1]:
        adv = [sub(power(T, M, x), x) for x in all_v]
        small = [sub(power(T, M, x), x) for x in span_generators]
        assert rank(adv+span_generators) == levels[-1]
        levels.append(rank(adv))
        all_v, span_generators = adv, small
    assert levels == ws
    return sum((k+1)*(levels[k]-levels[k+1]) for k in range(len(levels)-1))


t1 = lambda z: (z[0]+z[1], z[1]+z[2], z[2])
t2 = lambda z: (z[0]+z[1], z[1], z[2]+z[3], z[3], -z[4])
t3 = lambda z: (-z[1]+z[2], z[0]+z[3], -z[3], z[2])
assert graded(t1, [(0, 0, 1)], 1, [3, 2, 1, 0]) == 6
assert graded(t2, [(0, 1, 0, 0, 1), (0, 0, 0, 1, 1)], 2, [5, 2, 0]) == 7
assert graded(t3, [(0, 0, 1, 0), (0, 1, 0, 0)], 4, [4, 2, 0]) == 6
for T, B, M, ws in [(t1, [(0, 0, 1)], 1, [3, 2, 1, 0]),
                    (t2, [(0, 1, 0, 0, 1), (0, 0, 0, 1, 1)], 2, [5, 2, 0]),
                    (t3, [(0, 0, 1, 0), (0, 1, 0, 0)], 4, [4, 2, 0])]:
    S = lambda v: power(T, 1+3*M, v)
    assert graded(S, B, M, ws) == graded(T, B, M, ws)


def trajectory(T, A, n):
    out = {(0,)*len(A[0])}
    row = A
    for _ in range(n):
        out = {plus(x, y) for x in out for y in row}
        row = [T(y) for y in row]
    return out


def exact_binary(n):
    return (n+1) + (n-1)*n*(n+1)//6


for n in range(1, 17):
    plain = trajectory(lambda z: (z[0]+z[1], z[1]), [(0, 0), (0, 1)], n)
    assert len(plain) == exact_binary(n)
    nil = trajectory(lambda z: (0, z[1]+z[2], z[2]), [(0, 0, 0), (1, 0, 1)], n)
    assert len(nil) == 2*exact_binary(n-1)
    hidden = trajectory(lambda z: (2*z[0], z[1]+z[2], z[2]), [(1, 0, 0), (1, 0, 1)], n)
    assert len(hidden) == len(plain)
print("graded ranks: 3 operators and their strides, including a complex Jordan pair")
print("exact observation counts: 48 supports including transient and invisible coordinates")
