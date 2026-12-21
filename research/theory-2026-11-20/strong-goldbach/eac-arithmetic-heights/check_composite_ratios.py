#!/usr/bin/env python3
"""Exact algebra for CompositeRatios.md, with no floating-point L-values."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, gcd, prod

from check_both_composite import factors
from check_moving_determinant import divisors, moebius
from finite import require


# A monomial labelled k stands for k**(-1/(m log N)).
def collect(items):
    acc = Counter()
    for k, c in items:
        acc[k] += c
    return {k:c for k,c in acc.items() if c}


def multiply(A, B):
    return collect((i*j,v*w) for i,v in A.items() for j,w in B.items())


def zprod(n, k):
    out = {1:1}
    for p in factors(n):
        out = multiply(out, {1:1,p**k:-1})
    return out


def zdiv(n, k):
    return collect((d**k,moebius(d)) for d in divisors(n))


def bernstein(m):
    # Rational test data with flat endpoints. The identities are polynomial
    # in these data, and do not require sampling the analytic cutoff.
    vals = [max(Q(0), min(Q(1), Q(3*j,m)-1)) for j in range(m+1)]
    return collect((j+i, vals[j]*comb(m,j)*comb(m-j,i)*(-1)**i)
                   for j in range(m+1) for i in range(m-j+1))


def check_coeffs():
    cases = vanished = products = 0
    for m in (3,4,5,7,10):
        c = bernstein(m)
        require(0 not in c and sum(c.values())==1 and sum(a*z for a,z in c.items())==0, c)
        for n in range(2, 351):
            def weight(d):
                return collect((d**(m*a),v) for a,v in c.items())
            F = collect((k, v*moebius(d)) for d in divisors(n) for k,v in weight(d).items())
            first = multiply({1:m,n:-m},F)
            second = multiply(collect([(1,-m)]+[(k,v*m) for k,v in weight(n).items()]),
                              zprod(n,1))
            actual = collect([*first.items(), *second.items()])
            shifts = [(1,0,-m)]
            for a,v in c.items():
                shifts.extend([(m*a,0,m*v),(m*a,1,-m*v),(1,m*a,m*v)])
                require(zdiv(n,m*a)==zprod(n,m*a), ("Euler",m,n,a))
                products += 1
            combined = collect((n**b*d, t*v) for a,b,t in shifts
                               for d,v in zdiv(n,a).items())
            require(combined==actual, ("shifts",m,n))
            if factors(n)==(n,):
                require(not actual, ("prime",m,n))
                vanished += 1
            cases += 1
    print("formal ratio combinations PASS", cases, "prime zeros", vanished,
          "Euler products", products)


def check_parity():
    # Direct character tables on products of C2 and C4, written as powers
    # of i. The input tables are verified before any transform is used.
    tables = {
        8: [[1,3], [1,5]],
        12: [[1,5], [1,7]],
        16: [[1,15], [1,3,9,11]],
        20: [[1,11], [1,3,9,7]],
        24: [[1,5], [1,7], [1,23]],
        30: [[1,11], [1,7,19,13]],
        40: [[1,21], [1,31], [1,3,9,27]],
    }
    from itertools import product
    checked = 0
    for N, generators in tables.items():
        units = [u for u in range(1,N) if gcd(u,N)==1]
        ids = list(product(*(range(len(g)) for g in generators)))
        char = []
        for js in ids:
            row = {prod(g[i] for i,g in zip(ii,generators))%N:
                   sum(i*j*(4//len(g)) for i,j,g in zip(ii,js,generators))%4 for ii in ids}
            require(set(row)==set(units), ("units",N))
            require(all(row[x*y%N]==(row[x]+row[y])%4 for x in units for y in units), ("table",N))
            char.append(row)
        require(len({tuple(r[x] for x in units) for r in char})==len(units), ("distinct",N))
        for x in units:
            for y in units:
                counts = Counter((r[N-1]+r[x]-r[y])%4 for r in char)
                require(counts[1]==counts[3] and counts[0]-counts[2]==len(units)*(x+y==N),
                        ("parity",N,x,y))
                checked += 1
    print("exact signed character projections PASS",checked)


if __name__ == "__main__":
    check_coeffs()
    check_parity()
