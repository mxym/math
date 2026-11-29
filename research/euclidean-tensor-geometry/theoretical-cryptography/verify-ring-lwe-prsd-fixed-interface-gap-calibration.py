#!/usr/bin/env python3
"""Finite exact arithmetic checks for a fixed-grid calibration proof."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def sqrt_up(x, D):
    """A rational upper square-root approximation with error <= 1/D."""
    k = isqrt(x.numerator * D * D // x.denominator)
    return F(k + (F(k*k, D*D) < x), D)


def bit_products():
    count = 0
    ps = [F(k, 30) for k in range(31)]
    for p, q in product(ps, repeat=2):
        sz = p*(1-q)+q*(1-p)
        pm1 = (1-p)*q
        pp1 = p*(1-q)
        p0 = p*q+(1-p)*(1-q)
        assert pm1+p0+pp1 == 1
        assert pp1-pm1 == p-q and sz == pp1+pm1 >= abs(p-q)
        assert sz-(p-q)**2 == p*(1-p)+q*(1-q)
        # Bernoulli half of the confidence interval calculation.
        for x in (F(1,64), F(1,13), F(1,3), F(5,4)):
            assert (sz/2 + x)**2 >= 2*sz*x
            for vh in (sz, max(F(0), sz/2 - 3*x), F(1)):
                U = min(F(1), 2*vh+6*x)
                assert U >= sz
                count += 1
    return count


def interval():
    stop = 0
    comparisons = 0
    for k in (4,7,10,13):
        N = 2**k
        x = F(1, N)
        e = F(1,100*N*N)
        for j, vhat in product(range(-16,17), (F(1,32),F(1,4),F(7,9),F(1))):
            d = F(j,16)
            if abs(d) > vhat:     # not an empirical pair fixture
                continue
            U = min(1, 2*vhat + 6*x)
            D = N*N
            r = sqrt_up(2*U*x, D) + 2*x + 2*e
            assert (r-2*x-2*e)**2 >= 2*U*x
            assert max(0, r-2*x-2*e-F(1,D))**2 <= 2*U*x
            comparisons += 1
            if abs(d) <= 3*r:
                continue
            low = abs(d)-r
            assert 0 < low and low > F(2,3*N)
            assert abs(d)+r < 2*low
            for b in (d-r,d,d+r):
                assert (b>0)==(d>0) and abs(b)/2 <= low <= abs(b)
                kappa = -(-2*low.denominator//low.numerator)
                assert F(2,kappa) <= abs(b) and kappa <= 4/abs(b)+1
            stop += 1
    assert stop>0
    return comparisons, stop


def grid():
    n = 0
    for q,h in product(range(2,17), range(5)):
        m=q*2**h
        def encode(x):
            return (m*(x%1)).__floor__()
        for j,r in product(range(-q,q+1), range(-q,q+1)):
            for d in (F(0), F(1,3), F(2,3), F(1)):
                x = (j+d)/m
                assert encode(x+F(r,q))==(encode(x)+r*2**h)%m
                n+=1
        assert {encode(F(2*x+1,2*m)) for x in range(m)}==set(range(m))
    return n


if __name__ == "__main__":
    print("PASS paired bit algebra / intervals / grid:", bit_products(), interval(), grid())
