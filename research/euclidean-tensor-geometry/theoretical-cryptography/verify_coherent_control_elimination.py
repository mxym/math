#!/usr/bin/env python3
"""Exact finite checks for FactorCoherentControlElimination.md."""
from fractions import Fraction as F
from itertools import product
from random import Random


def bit(x, i):
    return (x >> i) & 1


def dot(x, y):
    return (x & y).bit_count() & 1


def mul(p, q):
    a, b, r = p
    c, d, s = q
    return a ^ c, b ^ d, r ^ s ^ dot(b, c)


def conj(p, gate):
    a, b, r = p
    g, i, j = gate
    if g == "h":
        u, v = bit(a, i), bit(b, i)
        return a ^ ((u ^ v) << i), b ^ ((u ^ v) << i), r ^ (u & v)
    if g == "x":
        return a, b, r ^ bit(b, i)
    if g == "z":
        return a, b, r ^ bit(a, i)
    if g == "cx":
        return a ^ (bit(a, i) << j), b ^ (bit(b, j) << i), r
    if g == "cz":
        return a, b ^ (bit(a, i) << j) ^ (bit(a, j) << i), r ^ (bit(a, i) & bit(a, j))
    raise AssertionError(g)


def native(vector, gate):
    g, i, j = gate
    out = [0]*len(vector)
    for z, w in enumerate(vector):
        if g == "h":               # unit norm factor 1/sqrt(2) tracked outside
            u = z & ~(1 << i)
            out[u] += w
            out[u | (1 << i)] += w*(-1)**bit(z, i)
        else:
            t, sign = z, 0
            if g == "x":
                t ^= 1 << i
            elif g == "z":
                sign = bit(z, i)
            elif g == "cx":
                t ^= bit(z, i) << j
            elif g == "cz":
                sign = bit(z, i) & bit(z, j)
            else:
                raise AssertionError(g)
            out[t] += w*(-1)**sign
    return out


def anf_eval(terms, x):
    return sum((x & t) == t for t in terms) & 1


def anf_degree(values):
    a = values[:]
    for i in range(len(a).bit_length()-1):
        for x in range(len(a)):
            if bit(x, i):
                a[x] ^= a[x ^ (1 << i)]
    return max((x.bit_count() for x, z in enumerate(a) if z), default=-1)


def direct(k, n, word, suffix, output):
    dim = 1 << (k+n)
    v = [0]*dim
    v[0] = 1
    h = 0
    for i in range(k):
        v = native(v, ("h", i, 0))
        h += 1
    for instruction in word:
        if instruction[0] == "C":
            _, (g, i, j) = instruction
            v = native(v, (g, i+k, j+k))
            h += g == "h"
        elif instruction[0] == "D":
            v = [w*(-1)**anf_eval(instruction[1],z) for z,w in enumerate(v)]
        else:
            _, terms, a, b = instruction
            out = [0]*dim
            for z, w in enumerate(v):
                if anf_eval(terms, z):
                    out[z ^ (a << k)] += w*(-1)**dot(z >> k, b)
                else:
                    out[z] += w
            v = out
    for gate in suffix:
        v = native(v, gate)
        h += gate[0] == "h"
    assert sum(w*w for w in v) == 1 << h
    return F(sum(w*w*(-1)**bit(z, output) for z, w in enumerate(v)), 1 << h)


def eliminate(k, n, word, suffix, output, degree):
    u, v, s = 0, 1 << output, 0
    for gate in reversed(suffix):
        u, v, s = conj((u, v, s), gate)
    mask = (1 << k)-1
    p, q = u >> k, v >> k
    shift, zlab = u & mask, v & mask
    active = [item[1] for item in word if item[0] == "C"]

    def P(x):
        op = 0, 0, 0
        for item in word:
            if item[0] == "C":
                op = conj(op, item[1])
            elif item[0] == "D":
                a, b, r = op
                op = a, b, r ^ anf_eval(item[1],x)
            else:
                _, terms, a, b = item
                if anf_eval(terms, x):
                    op = mul((a, b, 0), op)
        return op

    a_values, phases, total = [], [], 0
    for x in range(1 << k):
        a, b, r = P(x)
        ap, bp, rp = P(x ^ shift)
        av, bv = p ^ a ^ ap, q ^ b ^ bp
        phase = r ^ rp ^ s ^ dot(zlab, x) ^ dot(bp, a ^ ap) ^ dot(bp, p) ^ dot(q, a)
        # Cross-check the explicit telescoping sign against raw Pauli products.
        bare = mul(mul((ap, bp, rp ^ dot(ap, bp)), (p, q, 0)),(a, b, r))
        assert bare == (av, bv, phase ^ s ^ dot(zlab, x))
        for gate in reversed(active):
            av, bv, phase = conj((av, bv, phase), gate)
        a_values.append(av)
        phases.append(phase)
        total += (-1)**phase if av == 0 else 0
    assert all(anf_degree([bit(a, i) for a in a_values]) <= degree-1 for i in range(n))
    assert anf_degree(phases) <= 2*degree-1
    return F(total, 1 << k), anf_degree(phases)


def test_physical():
    k, n = 4, 1
    w = [("P", [3], 1, 0), ("P", [12], 0, 1)]
    suffix = [("h", 3, 0)]
    assert eliminate(k, n, w, suffix, 3, 2) == (F(3, 4), 3)
    assert direct(k, n, w, suffix, 3) == F(3, 4)
    rng = Random(2042026)
    def gate(n):
        g = rng.choice(("h", "x", "z", "cx", "cz"))
        i, j = rng.sample(range(n), 2)
        return g, i, j
    for d in [1, 2, 3]:
        for t in range(48):
            k, n = 5, 2
            masks = [m for m in range(1 << k) if m.bit_count() <= d]
            w = [("C", gate(n)) if rng.randrange(2) else
                 ("P", rng.sample(masks, rng.randrange(1, 5)),
                  rng.randrange(1 << n), rng.randrange(1 << n))
                 for _ in range(12)]
            cap = [m for m in range(1 << k) if m.bit_count() <= 2*d]
            w.insert(rng.randrange(len(w)+1), ("D", rng.sample(cap, 5)))
            suffix = [gate(k+n) for _ in range(8)]
            out = rng.randrange(k+n)
            assert eliminate(k, n, w, suffix, out, d)[0] == direct(k, n, w, suffix, out)
    print("exact physical Clifford/Pauli coherent branches and telescoping phase degrees")


def xor_sum(a):
    n = 0
    for x in a:
        n ^= x
    return n


def Bmul(rows, x):
    return sum(dot(row, x) << i for i, row in enumerate(rows))


def test_pencil():
    d = 3
    for x in range(1 << d):
        B = [1 | ((x & 1) << 1) | (x & 4), 2 | ((x & 2) << 1), 4]
        def inv(z):
            N = lambda q: Bmul(B, q) ^ q
            assert N(N(N(z))) == 0
            return z ^ N(z) ^ N(N(z))
        for z in range(1 << d):
            assert Bmul(B, inv(z)) == z
        for w in range(1 << d):
            b, c, const = x ^ w, (x | w) & 7, dot(x, w)
            total = sum((-1)**(dot(l, Bmul(B, r)) ^ dot(l, b) ^ dot(c, r) ^ const)
                        for l, r in product(range(1 << d), repeat=2))
            assert F(total, 1 << (2*d)) == F((-1)**(const ^ dot(c, inv(b))), 1 << d)
        # A native controlled-affine Fourier sandwich has the variable inverse action.
        # Fix the control bits to x and verify on each active basis vector exactly.
        for a in range(1 << d):
            v = [int(y == a) for y in range(1 << d)]
            for i in range(d):
                v = native(v, ("h", i, 0))
            for i,j in [(1,0),(2,0),(2,1)]:
                if bit(B[j],i):
                    v = native(v, ("cx",i,j))
            for i in range(d):
                v = native(v, ("h", i, 0))
            target = next(y for y in range(1 << d)
                          if all(dot(y, Bmul(B, 1 << j)) == bit(a, j) for j in range(d)))
            assert v == [(1 << d) * int(y == target) for y in range(1 << d)]
    print("exact variable inverse hyperbolic normalization, phase, and native Fourier action")


if __name__ == "__main__":
    test_physical()
    test_pencil()
