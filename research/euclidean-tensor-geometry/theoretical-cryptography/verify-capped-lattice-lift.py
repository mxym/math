#!/usr/bin/env python3
"""Standalone checks for capped-lattice-lift.md (Python 3 stdlib)."""
from fractions import Fraction as Q
from math import exp, expm1, factorial, log, log1p, sinh, sqrt


B0 = 8*log(2)


def rational_triangular_witness():
    # Curvature 5.264, transverse dual squared length 3/4.
    a = Q(658, 125)
    beta = a / Q(3, 4)
    lo, hi = Q(4, 25), Q(21, 25)
    d = beta/2
    for n in (18, 20, 22):
        assert n % 2 == 0
        # Even Taylor polynomial upper-bounds exp(-d*t^2) by Lagrange.
        gauss_integral_upper = sum(
            (-d)**i/factorial(i)*(hi**(2*i+1)-lo**(2*i+1))/(2*i+1)
            for i in range(n+1)
        )
        # Positive Taylor terms lower-bound exp(a/8).
        exp_lower = sum((a/8)**i/factorial(i) for i in range(n+1))
        lhs_deficit_lower = hi-lo-2*gauss_integral_upper
        rhs_deficit_upper = 2-exp_lower
        cert = lhs_deficit_lower-rhs_deficit_upper
        assert cert > Q(9, 100000)
    return float(cert)


def bisect_root(fn, lo, hi, steps=63):
    assert fn(lo) <= 0 and fn(hi) >= 0
    for _ in range(steps):
        mid = (lo+hi)/2
        if fn(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def logS(beta, u):
    return (B0-beta)/8-beta*u*u/2+log1p(2*sinh(beta*u/4)**2)


def halfwindow(beta):
    if beta <= B0:
        return 0
    return bisect_root(lambda u: logS(beta,u), 0, .5)


def cap_deficit(beta):
    u = halfwindow(beta)
    if not u:
        return 0
    steps = 1024
    h = u/steps
    # Simpson on [0,u], then reflect; stable in a shrinking window.
    vals = [-expm1(logS(beta,h*i)) for i in range(steps+1)]
    return 2*h/3*(vals[0]+vals[-1]+4*sum(vals[1:-1:2])+2*sum(vals[2:-1:2]))


def profile(beta, b, x):
    x = abs(x)
    if x <= b:
        return exp(-beta*x*x/2)
    if x < 1:
        return -expm1(-beta*(1-x)**2/2)
    return 0


def profiles():
    n = 0
    for beta in (B0, B0+.0001, B0+.025, 6., 7., 8., 10., 40., 100.):
        u = halfwindow(beta)
        b = .5+u
        residual = lambda x: log(profile(beta,b,x))+beta*x*x/2
        for i in range(1001):
            t = i/1000
            value = profile(beta,b,t)+profile(beta,b,t-1)
            expected = min(1,exp(logS(beta,t-.5)))
            assert value <= 1+3e-14 and abs(value-expected) <= 4e-14
            n += 1
        for i in range(1,500):
            x = i/500
            y = .0001
            assert residual(x) >= (residual(x-y)+residual(x+y))/2-3e-13
            n += 1
    return n


def asymptotic():
    k = 1/(6*sqrt(B0*(B0-4)))
    errs = []
    for dl in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
        v = cap_deficit(B0+dl)/dl**1.5
        errs.append(abs(v/k-1))
    assert all(b<a for a,b in zip(errs,errs[1:]))
    assert errs[-1] < 2e-6
    k2 = 2*B0/(3*sqrt(B0-4))
    def angle_root(rho):
        r = 1-rho*rho
        return bisect_root(lambda a: cap_deficit(a/r)+2*expm1((a-B0)/8),B0*r,B0)
    ratios = [(B0-angle_root(rho))/rho**3/k2 for rho in (.1,.05,.025,.0125,.00625,.003125)]
    assert all(a<b for a,b in zip(ratios,ratios[1:])) and .995 < ratios[-1] < 1.001
    tri = angle_root(.5)
    assert 5.26368339 < tri < 5.26368341
    return errs[-1], ratios[-1], tri


if __name__ == "__main__":
    print("PASS exact rational triangular witness, margin:", rational_triangular_witness())
    print("PASS wrapped profiles and residual concavity checks:", profiles())
    print("PASS shrinking mass/angle windows and triangular scalar root:", asymptotic())
