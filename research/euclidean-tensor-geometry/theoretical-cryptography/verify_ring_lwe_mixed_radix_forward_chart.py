#!/usr/bin/env python3
"""Exact synthetic checks for the mixed-radix forward chart (no cryptographic data)."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random


def frac(x):
    return x % 1


def chart(q, z):
    y = [F(0)] * (len(q) + 1)
    for i in reversed(range(len(q))):
        y[i] = (F(z[i]) + y[i + 1]) / q[i]
    return tuple(y[:-1])


def exact_matrices():
    count = 0
    for k in range(1, 5):
        for q in product(range(2, 7), repeat=k):
            Q = prod(q)
            for j in range(k):
                e = tuple(int(i == j) for i in range(k))
                y = chart(q, e)
                expected = tuple(F(1, prod(q[i:j+1])) if i <= j else F(0) for i in range(k))
                assert y == expected
                last = chart(q, tuple(int(i == k-1) for i in range(k)))
                assert all((a - prod(q[j+1:])*b).denominator == 1 for a,b in zip(y,last))
            for z in (tuple(range(k)), tuple((-1)**i * (i*i+1) for i in range(k))):
                y = chart(q, z)
                h = z[0]
                for j in range(1, k):
                    h = q[j]*h + z[j]
                assert Q*y[0] == h
                assert all(frac(y[i]) == frac(F(prod(q[:i])*h,Q)) for i in range(k))
            count += 1
    return count


def exact_cosets():
    count = 0
    for q in ((2,), (2,3,2), (4,5), (2,4), (2,3,5), (2,2,3,2)):
        Q = prod(q)
        k = len(q)
        gs = tuple(prod(q[:i]) for i in range(k))
        target = [tuple(frac(F(a*g,Q)) for g in gs) for a in range(Q)]
        source = {tuple(F(a,b) for a,b in zip(x,q)) for x in product(*(range(b) for b in q))}
        assert len(set(target)) == len(source) == Q
        for idx, v in enumerate(target):
            assert Q*v[0] == idx
            scrambled = set()
            for x in source:
                f = tuple(frac(a-b) for a,b in zip(v,x))
                then = tuple(frac(a-b) for a,b in zip(v,f))
                assert then == x
                assert all((F(qi)*(fi-vi)).denominator == 1 for qi,fi,vi in zip(q,f,v))
                scrambled.add(f)
                count += 1
            assert len(scrambled) == Q
    return count


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def exact_complete_square():
    trials = 0
    rng = Random(20261130)
    for k in range(1, 7):
        for _ in range(120):
            a,b = zip(*[(F(rng.randrange(-7, 8), rng.randrange(1,9)),
                         F(rng.randrange(-7, 8), rng.randrange(1,9)))
                        for i in range(k)])
            row1 = tuple(t for p,q in zip(a,b) for t in (p,-q))
            row2 = tuple(t for p,q in zip(a,b) for t in (q,p))
            ss = dot(row1,row1)
            assert dot(row1,row2) == 0 and dot(row2,row2) == ss
            beta2 = max(F(1,11), sum((abs(x)+abs(y))**2 for x,y in zip(a,b)))
            assert ss <= beta2
            z = [F(rng.randrange(-7,8), rng.randrange(1,10)) for i in range(2*k)]
            x = [F(rng.randrange(-7,8), rng.randrange(1,10)) for i in range(2)]
            az = [dot(r,z) for r in (row1,row2)]
            assert dot(az,az) <= beta2*dot(z,z)
            mean = [(x[0]*p + x[1]*q)/(beta2+ss) for p,q in zip(row1,row2)]
            w = [u-v for u,v in zip(z,mean)]
            aw = [dot(r,w) for r in (row1,row2)]
            x_az = [u-v for u,v in zip(x,az)]
            left = dot(z,z)+dot(x_az,x_az)/beta2
            right = dot(w,w)+dot(aw,aw)/beta2+dot(x,x)/(beta2+ss)
            assert left == right
            trials += 1
    return trials


if __name__ == "__main__":
    counts = exact_matrices(), exact_cosets(), exact_complete_square()
    assert counts == (780, 2088, 720), counts
    print("PASS mixed radix: exact chart/carry, coset pairs, square completions", counts)
