#!/usr/bin/env python3
"""Exact finite support-group, character orbit and specialization panels."""
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod
from random import Random


def strip(n, p):
    if not p:
        return n, 1
    v = 1
    while n % p == 0:
        n //= p
        v *= p
    return n, v


def cosets(ns):
    return list(product(*(range(n) for n in ns)))


def subgroup(ns, generators):
    zero = (0,) * len(ns)
    out = {zero}
    pending = [zero]
    for x in pending:
        for y in generators:
            z = tuple((a + b) % n for a, b, n in zip(x, y, ns))
            if z not in out:
                out.add(z)
                pending.append(z)
    return out


def order(ns, g):
    return lcm(*(n // gcd(n, x) for x, n in zip(g, ns)))


def check_characters():
    rng = Random(190931)
    groups = [(4,), (12,), (4, 4), (2, 6), (3, 9), (4, 5),
              (2, 3, 4), (2, 2, 9), (3, 6), (5, 8)]
    checks = 0
    images = 0
    for ns in groups:
        nodes = cosets(ns)
        for p in (0, 2, 3, 5):
            moduli = tuple(strip(n, p)[0] for n in ns)
            chars = cosets(moduli)
            for panel in range(22):
                generators = rng.sample(nodes, rng.randint(1, min(4, len(nodes))))
                h = subgroup(ns, generators)
                restrictions = {
                    tuple(sum((Fraction(a * (x % m), m)
                               for a, x, m in zip(k, g, moduli)), Fraction(0)) % 1
                          for g in generators)
                    for k in chars
                }
                pfree_count = sum(strip(order(ns, g), p)[1] == 1 for g in h)
                assert len(restrictions) == pfree_count == strip(len(h), p)[0]
                images += len(restrictions)
                checks += 1
    return checks, images


class Finite:
    """Prime field or the specified small polynomial field."""
    def __init__(self, p, modulus=None):
        self.p = p
        if modulus is None:
            self.q = p
            self.add = [[(x + y) % p for y in range(p)] for x in range(p)]
            self.mul = [[x * y % p for y in range(p)] for x in range(p)]
            self.neg = [(-x) % p for x in range(p)]
        else:
            k = len(modulus)
            q = self.q = p ** k
            digits = [tuple(x // (p ** j) % p for j in range(k)) for x in range(q)]
            place = [p ** j for j in range(k)]
            self.add = [[sum(((a + b) % p) * w for a, b, w in zip(x, y, place))
                         for y in digits] for x in digits]
            self.neg = [sum((-a % p) * w for a, w in zip(x, place)) for x in digits]
            def multiply(x, y):
                z = [0] * (2 * k - 1)
                for i, a in enumerate(x):
                    for j, b in enumerate(y):
                        z[i + j] += a * b
                for i in reversed(range(k, 2 * k - 1)):
                    for j, a in enumerate(modulus):
                        z[i - k + j] -= z[i] * a
                return sum((z[j] % p) * place[j] for j in range(k))
            self.mul = [[multiply(x, y) for y in digits] for x in digits]
        self.inv = [0] + [self.mul[x].index(1) for x in range(1, self.q)]

    def power(self, b, e):
        if e < 0:
            return self.power(self.inv[b], -e)
        r = 1
        while e:
            if e % 2:
                r = self.mul[r][b]
            b = self.mul[b][b]
            e //= 2
        return r


def krylov(ns, exps, coefs, field, base):
    # Specialize B-monomials to nonzero scalars in a small field, then
    # compute the exact rank sequence of 1, x, x^2, ... in the resulting algebra.
    add, mul, neg, inv = field.add, field.mul, field.neg, field.inv
    nodes = cosets(ns)
    slot = {row: i for i, row in enumerate(nodes)}
    d = len(nodes)
    use = []
    for term, coef in zip(exps, coefs):
        edges = []
        for y in nodes:
            qr = [divmod(a + b, n) for a, b, n in zip(term, y, ns)]
            c = coef
            for (quot, _), b in zip(qr, base):
                c = mul[c][field.power(b, quot)]
            edges.append((slot[tuple(residue for _, residue in qr)], c))
        use.append(edges)
    x = [1] + [0] * (d - 1)
    reduced_rows = {}
    for k in range(d + 1):
        row = x[:]
        for i in range(d):
            if not row[i]:
                continue
            if i in reduced_rows:
                c = neg[row[i]]
                ref = reduced_rows[i]
                for j in range(i, d):
                    row[j] = add[row[j]][mul[c][ref[j]]]
            else:
                c = inv[row[i]]
                reduced_rows[i] = [mul[c][val] for val in row]
                break
        else:
            return k
        nxt = [0] * d
        for edges in use:
            for u, (v, c) in enumerate(edges):
                if x[u] and c:
                    nxt[v] = add[nxt[v]][mul[x[u]][c]]
        x = nxt
    raise AssertionError("finite algebra Krylov rank exceeded dimension")


def check_degrees():
    rng = Random(191134)
    cases = [
        (0, 101, None, [(4,), (2, 3), (4, 5), (6, 6), (3, 3, 2)]),
        (2, 2, [1, 0, 1, 1, 1, 0, 0, 0], [(4,), (4, 4), (12,), (4, 6), (2, 2, 6)]),
        (3, 3, [2, 1, 0, 0], [(9,), (6, 9), (3, 3, 2), (3, 3), (6, 6)]),
    ]
    panels = specializations = drops = 0
    for logical_p, p, poly, groups in cases:
        field = Finite(p, poly)
        for ns in groups:
            nodes = cosets(ns)
            for trial in range(12):
                pos = rng.sample(nodes, rng.randint(1, min(5, len(nodes))))
                h = subgroup(ns, pos)
                tame = strip(len(h), logical_p)[0]
                p_expo = max(strip(order(ns, z), logical_p)[1] for z in h)
                expected = tame * p_expo
                # Nonzero coefficients on these distinct exponent cosets, verifying
                # both exact rank at some specialization and upper bounds at all.
                exps = [tuple(x + n * rng.randint(-1, 2) for x, n in zip(row, ns))
                        for row in pos]
                coef = [rng.randrange(1, p) for _ in pos]
                got = []
                for _ in range(3):
                    b = [rng.randrange(1, field.q) for _ in ns]
                    got.append(krylov(ns, exps, coef, field, b))
                assert max(got) == expected, (logical_p, ns, pos, got, expected)
                specializations += len(got)
                panels += 1
                drops += int(expected < len(h))
    return panels, specializations, drops


def main():
    print("Finite-character panels / total distinct restrictions:", *check_characters())
    print("Exact Krylov degree panels / specializations / wild-rank degree drops:",
          *check_degrees())


if __name__ == "__main__":
    main()
