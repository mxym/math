from fractions import Fraction as Q
from itertools import product
from random import Random
from math import lcm


def submodule(gens, modulus):
    S = {(0, 0)}
    for a, b in gens:
        if (a, b) in S:
            continue
        S = {((x+i*a) % modulus, (y+i*b) % modulus)
             for (x, y) in S for i in range(modulus)}
    return S


def add(x, y, modulus):
    return tuple((a+b) % modulus for a, b in zip(x, y))


def op(x, y, modulus, dual):
    a, b = x
    c, d = y
    if dual:
        return a*c % modulus, (a*d+b*c) % modulus
    return a*c % modulus, b*d % modulus


rng = Random(389005)
panels = local_blocks = good = no_unit = generator_checks = nonfree = 0
for p, exponent, dual in [(2, 1, True), (2, 2, True), (3, 1, True),
                          (3, 2, True), (3, 1, False), (3, 2, False)]:
    mod = p**exponent
    R = list(product(range(mod), repeat=2))
    one = (1, 0) if dual else (1, 1)
    def mul(x, y):
        return op(x, y, mod, dual)
    def unit(x):
        return x[0] % p != 0 and (dual or x[1] % p != 0)
    def rad(x):
        return x[0] % p == 0 and (dual or x[1] % p == 0)
    for t in range(50):
        gens = [tuple(rng.randrange(mod) for _ in range(2))
                for _ in range(rng.randrange(1, 3))]
        U = submodule(gens, mod)
        if t % 2 == 0:
            h = rng.choice([v for v in R if unit(v)])
            vgens = [mul(h, v) for v in gens]
        else:
            for _ in range(20):
                vgens = [tuple(rng.randrange(mod) for _ in range(2))
                         for _ in gens]
                if len(submodule(vgens, mod)) == len(U):
                    break
            else:
                continue
        V = submodule(vgens, mod)
        assert len(U) == len(V)
        B = {r for r in R if all(mul(r, v) in U for v in gens)}
        L = {r for r in R if all(mul(r, v) in V for v in gens)}
        J = {r for r in B if rad(r)}
        if dual or len({(r[0] % p, r[1] % p) for r in B}) == p:
            idem = [one]
        else:
            idem = [(1, 0), (0, 1)]
        assert all(i in B and mul(i, i) == i for i in idem)
        lifts = []
        for i in idem:
            Li = {mul(i, x) for x in L}
            Ji = {mul(i, x) for x in J}
            sub = submodule({mul(x, y) for x in Ji for y in Li}, mod)
            assert sub <= Li
            local_blocks += 1
            if len(Li) != p*len(sub):
                break
            l = min(Li - sub)
            assert {mul(l, mul(i, x)) for x in B} == Li
            generator_checks += 1
            lifts.append(l)
        if len(lifts) == len(idem):
            l = (0, 0)
            for x in lifts:
                l = add(l, x, mod)
            predicted = unit(l)
        else:
            predicted = False
        actual = any(unit(l0) for l0 in L)
        assert predicted == actual
        if predicted:
            assert {mul(l, z) for z in U} == V
            assert {mul(l, z) for z in B} == L
        good += predicted
        no_unit += not predicted
        nonfree += exponent == 2 and len(U) not in (1, mod, mod**2)
        panels += 1

# A determinant-one rational matrix has a nontrivial p-adic slope:
# exact rational diagonal lattice hits are limited by the denominator.
diag_tests = hit_bound = 0
for p in (2, 3, 5, 7):
    for n in range(-13, 14):
        G = (Q(p)**n, Q(p)**(-n))
        D = lcm(*(z.denominator for z in G))*lcm(*((1/z).denominator for z in G))
        exact = []
        for t in range(-15, 16):
            v = (Q(p)**t/G[0], Q(p)**(-t)/G[1])
            if all(x.denominator == 1 and (1/x).denominator == 1 for x in v):
                exact.append(t)
            diag_tests += 1
        assert exact == [n] and abs(n) <= 2*D.bit_length()
        hit_bound += 1

print("Artin panels / local blocks / unit transporters / impossible / generator checks / nonfree panels:",
      panels, local_blocks, good, no_unit, generator_checks, nonfree)
print("Determinant-one nonunit tests / unique bounded hits:", diag_tests, hit_bound)
