#!/usr/bin/env python3
"""Exact tests of negative chains, constant obstruction, and twisted lattices."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random


def pheight(n, p):
    if n <= 0:
        raise ValueError("positive absolute gcd required")
    h = 0
    while n % p == 0:
        h += 1
        n //= p
    return h


def scale(a, k):
    return tuple(k * x for x in a)


def add(D, key, value, p):
    n = (D.get(key, 0) + value) % p
    if n:
        D[key] = n
    elif key in D:
        del D[key]


def panels():
    # a coefficient is a Laurent polynomial in a formal, possibly imperfect
    # constant z: a key consists of the spatial exponent and z-exponent.
    rng = Random(571090)
    ncase = checked = cancelled = nonperfect = nonlocalized = 0
    for p in (2, 3, 5):
        for localized in (0, 1, 2):
            for inside in (False, True):
                for case in range(32):
                    A = {}
                    want = {}
                    candidates = [(x, y) for x, y in product(range(-4, 5), repeat=2)
                                  if (x, y) < (0, 0) and gcd(abs(x), abs(y)) % p]
                    prim = rng.sample(candidates, 4)
                    for j, b in enumerate(prim):
                        if (case + j) % 3 == 0:
                            continue
                        q = 0 if inside or (case + j) % 2 else 1
                        V = rng.randrange(1, p)
                        add(want, (b, q), V, p)
                        add(A, (b, q), V, p)
                    # Hide the residual among exact differences of monomials.
                    for j in range(7):
                        b = rng.choice(prim)
                        h = rng.randrange(0, 5)
                        b = scale(b, p ** h)
                        q = rng.randrange(-4, 5)
                        V = rng.randrange(1, p)
                        add(A, (scale(b, p), p * q), V, p)
                        add(A, (b, q), -V, p)
                    const = case % p
                    if const:
                        add(A, ((0, 0), 0), const, p)
                    # Independent finite view of the inverse-Frobenius negative
                    # sum in the fully enlarged exponent/constant field.
                    depth = 5
                    largest_height = max(pheight(gcd(abs(b[0]), abs(b[1])), p)
                                         for b, q in A if b != (0, 0))
                    tail = {}
                    for (b, q), value in A.items():
                        if b == (0, 0):
                            continue
                        for j in range(1, largest_height + depth + 1):
                            scale_down = Fraction(1, p ** j)
                            add(tail, (scale(b, scale_down), q * scale_down), value, p)
                    all_b = list(prim)
                    for b in all_b:
                        for k in range(1, depth + 1):
                            den = p ** k
                            v = scale(b, Fraction(1, den))
                            direct_slice = {q: c for (b1, q), c in tail.items() if b1 == v}
                            predicted = {Fraction(q, den): c
                                         for (b1, q), c in want.items() if b1 == b}
                            assert direct_slice == predicted, (p, localized, case, b, k)
                            checked += 1
                    # finite residual reduction by group height, separately
                    # tracking the exact imperfection degrees in the coefficients.
                    reduced = {}
                    for (b, q), v in A.items():
                        if b == (0, 0):
                            continue
                        h = pheight(gcd(abs(b[0]), abs(b[1])), p)
                        f = Fraction(1, p ** h)
                        add(reduced, (scale(b, f), q * f), v, p)
                    assert reduced == want
                    bad_coeff = any(q != 0 for b, q in want)
                    bad_exps = any(any(x for x in b[localized:]) for b, q in want)
                    direct = const == 0
                    for b in prim:
                        for k in range(1, depth + 1):
                            v = scale(b, Fraction(1, p ** k))
                            for (b1, q), coefficient in tail.items():
                                if b1 == v:
                                    direct &= (all(x.denominator == 1 for x in b1[localized:])
                                               and q.denominator == 1)
                    assert direct == (not (const or bad_coeff or bad_exps))
                    cancelled += len(A) - len(want) - bool(const)
                    nonperfect += bad_coeff
                    nonlocalized += bad_exps
                    ncase += 1
    return ncase, checked, cancelled, nonperfect, nonlocalized


def twist_panels():
    cases = points = incoming = incompatible = 0
    for p in (2, 3, 5):
        # Nonperiodic p-adic expansion of 1 + sum p^(j!), j >= 2.
        # Finite residues suffice here; irrationality is not asserted by a check.
        alpha = 1 + sum(p ** i for i in (2, 6, 24))
        for n in range(1, 6):
            mod = p ** n
            fibers = {(x, alpha * x % mod) for x in range(mod)}
            assert len(fibers) == mod
            next_level = {(x, alpha*x % (p*mod)) for x in range(p*mod)}
            assert {(p*x, p*y) for x, y in fibers} == {
                   (x, y) for x, y in next_level if x % p == 0}
            # The split lattice has the same abstract finite quotient digits.
            split = {(x, 0) for x in range(mod)}
            assert {x for x, y in split} == {x for x, y in fibers}
            bad = sum((0, y) not in fibers for y in range(mod))
            assert bad == mod - 1
            points += len(fibers)
            incoming += mod
            incompatible += bad
            cases += 1
    return cases, points, incoming, incompatible


def main():
    print("Relative scalar panels / checked tails / cancelled parts / imperfection / blocked axes:",
          *panels())
    print("Twisted residue scales / unique fibre points / compatible inclusions / excluded vertical lifts:",
          *twist_panels())


if __name__ == "__main__":
    main()
