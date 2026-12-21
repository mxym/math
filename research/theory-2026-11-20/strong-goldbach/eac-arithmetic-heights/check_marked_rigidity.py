#!/usr/bin/env python3
"""Finite complementary divisor and weight tests for MarkedRigidity.md."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd

from check_both_composite import factors
from check_moving_determinant import divisors, moebius
from finite import require


def marks():
    count = hits = 0
    for n in range(2,320):
        if not moebius(n):
            continue
        for a in divisors(n):
            m = n//a
            if m<=1:
                continue
            for r in range(2,72):
                if not moebius(r) or gcd(n,r)>1 or moebius(m)!=moebius(r):
                    continue
                # Substitute i*i+3 for log p and retain the exact midpoint.
                f = lambda j: sum(p*p+3 for p in factors(j))
                x, y = f(m), f(r)
                w = x+y
                signed = Counter()
                for d in divisors(m):
                    for e in divisors(r):
                        signed[f(d)+f(e)] += moebius(d)*moebius(e)
                require(all(v==signed[w-t] for t,v in signed.items()), ("parity",n,a,r))
                # Symmetric piecewise linear cutoff with transition width w/20.
                total = 0
                for t,v in signed.items():
                    d = w-2*t
                    # omega = clamp(1/2 + 10*d/w); use denominator 2*w.
                    twice = min(2*w,max(0,w+20*d))
                    total += v*d*d*twice
                goal = (8*w*x*y if factors(m)==(m,) and factors(r)==(r,) else 0)
                require(total==goal, ("mixed term",a,m,r,total,goal))
                hits += goal>0
                count += 1
    print("complementary marked rows PASS",count,"prime outputs",hits)


def coefficient():
    count = 0
    for n in range(2,501):
        def lam(a):
            return ((a*17+4)%5)-2 if moebius(a) else 0
        # Complete additive weights are evaluated at log t, so the argument
        # of the merged coefficient is indexed exactly by t=(ad)^2/a.
        direct, merged = Counter(), Counter()
        for a in divisors(n):
            for d in divisors(n//a):
                direct[a*d*d] += lam(a)*moebius(d)
        for u in divisors(n):
            for a in divisors(u):
                merged[u*u//a] += lam(a)*moebius(u//a)
        require(direct==merged, ("mark and divisor",n))
        count += 1
    require(Q(12,100)+Q(1,19)+Q(1,4)+3*Q(27,1000)/2-Q(499,1000)<-Q(35,1000),
            "marked Type I")
    require(Q(1,19)/2+1==Q(39,38), "shift gain")
    print("grouped labels and margin PASS", count)


if __name__=="__main__":
    marks()
    coefficient()
