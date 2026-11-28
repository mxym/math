#!/usr/bin/env python3
"""Exact rational gap-coordinate, lattice-product and inverse checks."""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd
from random import Random


def coeff(n, k):
    if n >= 0:
        return comb(n, k) if k <= n else 0
    return (-1)**k * comb(k-n-1, k)


def power(alpha, n, x):
    return tuple(alpha**n * sum(coeff(n, j)*x[k-j] for j in range(k+1))
                 for k in range(len(x)))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def sums(xs, e):
    return tuple(sum(x[k] for x in xs) for k in range(e))


def vectors(alpha, gaps, ts):
    zero = (Q(0),) * len(ts[0])
    return tuple(sub(x, power(alpha, g, t))
                 for x, t, g in zip((zero,)+ts, ts, gaps)) + (ts[-1],)


def integer(v):
    return all(a.denominator == 1 for a in v)


def magnitude(x):
    return max(map(abs, x))


def run():
    rng = Random(842)
    mixed = inverse = divisors = boundary = 0
    for alpha in (Q(2,3), Q(3,2), Q(-2,5), Q(-7,3), Q(2), Q(-3)):
        for e in (1, 2, 3, 4):
            for _ in range(14):
                gaps = tuple(rng.randrange(e, 3*e+9) for _ in range(rng.randrange(1, 12)))
                starts = [rng.randrange(-25, 26)]
                for g in gaps:
                    starts.append(starts[-1]+g)
                ts = tuple(tuple(Q(rng.randrange(-12,13), rng.randrange(1,5))
                                 for _ in range(e)) for g in gaps)
                vs = vectors(alpha, gaps, ts)
                assert sums([power(alpha, u, v) for u,v in zip(starts, vs)], e) == (0,)*e
                vg = max(map(magnitude, vs))
                tg = max(max(magnitude(t), magnitude(power(alpha, g, t)))
                         for g,t in zip(gaps,ts))
                assert vg <= 2*tg
                if len(gaps)==1:
                    assert vg==tg
                for i,g in enumerate(gaps):
                    pre = sums([power(alpha, starts[j]-starts[i], vs[j])
                                for j in range(i+1)], e)
                    suf = sums([power(alpha, starts[j]-starts[i+1], vs[j])
                                for j in range(i+1,len(vs))], e)
                    assert pre == tuple(-t for t in power(alpha,g,ts[i]))
                    assert suf == ts[i]
                    inverse += 2
                b = alpha.denominator
                lattice_ts = tuple(tuple(Q(b**g*rng.randrange(-12,13)) for _ in range(e))
                                   for g in gaps)
                assert all(integer(v) for v in vectors(alpha,gaps,lattice_ts))
                if b > 1:
                    for i,g in enumerate(gaps):
                        perturbed = list(lattice_ts)
                        row = list(perturbed[i])
                        row[0] += b**(g-1)
                        perturbed[i] = tuple(row)
                        assert not all(integer(v) for v in vectors(alpha,gaps,tuple(perturbed)))
                        divisors += 1
                mixed += 1

    # Exhaust a small denominator grid without constructing the t_i from I_g.
    for a,b in ((2,3),(-3,2), (2,1),(-1,2)):
        alpha = Q(a,b)
        for e,gaps in ((1,(1,1,2)), (2,(2,3))):
            alphabet = tuple(Q(j,2) for j in range(-3,5))+(Q(b**max(gaps)),)
            for flat in product(alphabet, repeat=e*len(gaps)):
                ts = tuple(flat[e*i:e*(i+1)] for i in range(len(gaps)))
                actual = all(integer(v) for v in vectors(alpha,gaps,ts))
                expected = all((v/(b**g)).denominator==1
                               for g,t in zip(gaps,ts) for v in t)
                assert actual == expected
                boundary += 1

    # The one-dimensional exact half-spacing (including a negative root).
    scalar = 0
    for a in range(-6,7):
        for b in range(1,6):
            if not a or gcd(a,b)!=1:
                continue
            for g in range(1,9):
                prim = (-a**g, b**g)
                assert gcd(*prim)==1 and Q(a,b)**g * prim[1] + prim[0]==0
                assert magnitude(prim)==max(abs(a),b)**g
                scalar += 1
    print("rational block panels:",mixed,"; exact inverse halves:",inverse,
          "; denominator perturbations:",divisors)
    print("exhaustive gap tuples:",boundary,"; primitive scalar generators:",scalar)


if __name__ == "__main__":
    run()
