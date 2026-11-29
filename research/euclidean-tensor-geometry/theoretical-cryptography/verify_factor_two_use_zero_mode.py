#!/usr/bin/env python3
"""Checks of the two-use Pauli shear and affine-span additive scheme."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise SystemExit("Run this exact checker without -O.")


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def conj(a):
    return (a[0], -a[1])


def rot_num(v, z, x, b):
    # Twice U_P(z)v, P = X^x Z^b, with disjoint supports.
    s, t = add((1, 0), z), sub((1, 0), z)
    return [
        add(mul(s, v[k]), mul(t, mul((1 - 2 * dot(k ^ x, b), 0), v[k ^ x])))
        for k in range(len(v))
    ]


def dot(x, y):
    return (x & y).bit_count() & 1


def grid():
    roots = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    checks = 0
    for n in range(2, 5):
        d, bit = (1 << n), (1 << (n - 1))
        for u in range(bit):
            Vs = []
            for z in roots:
                Vs.append([
                    rot_num(rot_num([(int(k == a), 0) for k in range(d)], z, 0, u),
                            conj(z), bit, u)
                    for a in range(d)
                ])
            for w in range(bit):
                for a in range(d):
                    for b in range(d):
                        val = (0, 0)
                        for V in Vs:
                            for k in range(d):
                                val = add(val, mul(conj(V[b][k]), V[a][k ^ w]))
                        expect = (32 * (b in (a ^ w, a ^ w ^ bit)) if dot(u, w)
                                  else 64 * (b == (a ^ w)))
                        assert val == (expect, 0), (n, u, w, a, b, val, expect)
                        checks += 1
    print("two-use grid matrix entries:", checks)


def span_reduce(S, x):
    for y in S:
        x = min(x, x ^ y)
    return x


def span_add(S, x):
    x = span_reduce(S, x)
    return tuple(sorted((*S, x), reverse=True)) if x else S


def lin_apply(cols, x):
    res = 0
    for i, col in enumerate(cols):
        if x >> i & 1:
            res ^= col
    return res


def estimates(n, a, c, B, C, e, depth):
    def node(x, U, S, left):
        active = [dot(x, ai) ^ ci for ai, ci in zip(a, c)]
        varying = [next((u for u in U if dot(u, ai)), 0) for ai in a]
        for i, col in enumerate(C):
            if not varying[i] and active[i]:
                S = span_add(S, col)
        j = next((i for i, col in enumerate(C) if varying[i] and span_reduce(S, col)), None)
        mass = F(1, 1 << (n - len(U) + len(S)))
        if j is None:
            # Quotient the terminal equation mod S and measure its solvability.
            image = ()
            for u in U:
                image = span_add(image, span_reduce(S, lin_apply(B, u)))
            target = span_reduce(S, e ^ lin_apply(B, x))
            ans = F(0) if span_reduce(image, target) else mass / (1 << len(image))
            return (ans, F(0))
        if left == 0:
            return (F(0), mass)
        v = varying[j]
        W = tuple(u ^ (v if dot(u, a[j]) else 0) for u in U if u != v)
        x0 = x ^ (v if active[j] else 0)
        lo, err0 = node(x0, W, S, left - 1)
        hi, err1 = node(x0 ^ v, W, span_add(S, C[j]), left - 1)
        return (lo + hi, err0 + err1)
    return node(0, tuple(1 << i for i in range(n)), (), depth)


def exact_count(n, a, c, B, C, e):
    total = 0
    for x in range(1 << n):
        for coin in range(1 << len(a)):
            y = sum(((coin >> j & 1) * (dot(x, aj) ^ cj)) << j
                    for j, (aj, cj) in enumerate(zip(a, c)))
            total += (lin_apply(B, x) ^ lin_apply(C, y)) == e
    return F(total, 1 << (n + len(a)))


def affine_checks():
    rng = Random(452708)
    checks = 0
    for n, m, k in product(range(1, 6), range(1, 6), range(1, 5)):
        for _ in range(6):
            a, c = [rng.randrange(1 << n) for _ in range(m)], [rng.randrange(2) for _ in range(m)]
            B, C = [rng.randrange(1 << k) for _ in range(n)], [rng.randrange(1 << k) for _ in range(m)]
            e = rng.randrange(1 << k)
            truth = exact_count(n, a, c, B, C, e)
            for D in range(n + 1):
                estimate, err = estimates(n, a, c, B, C, e, D)
                assert estimate <= truth <= estimate + err
                assert 0 <= err <= F(3, 4) ** D
                if D == n:
                    assert estimate == truth and err == 0
                checks += 1
    print("affine approximation estimates:", checks)


def counting_digits():
    for w in range(8):
        assert sum(dot(w, s) for s in range(1, 8)) == 4 * bool(w)
    rng = Random(557473)
    for n in range(1, 7):
        for m in range(1, 12):
            clauses = [[(rng.randrange(n), rng.randrange(2)) for _ in range(3)] for _ in range(m)]
            cnt = 0
            weights = []
            for x in range(1 << n):
                words = [sum((((x >> i) & 1) ^ c) << j for j, (i, c) in enumerate(cl))
                         for cl in clauses]
                cnt += all(words)
                weights.append(sum(dot(w, s) for w in words for s in range(1, 8)))
            R, t = n + 1, 7 * m
            scaled = sum(1 << (R * (t - w)) for w in weights)
            assert ((scaled >> (R * (t - 4 * m))) & ((1 << R) - 1)) == cnt
            if cnt:
                assert sum(1 << (R * w) for w in weights) >= 1 << (4 * m * R)
            else:
                assert sum(1 << (R * w) for w in weights) <= 1 << (n + 4 * (m - 1) * R)
    print("3-CNF digit replays:", 66)


if __name__ == "__main__":
    grid()
    counting_digits()
    affine_checks()
    print("PASS")
