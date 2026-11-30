#!/usr/bin/env python3
"""Finite checks for the divisor-net argument; no external input or search target."""
from fractions import Fraction
from itertools import product
from math import gcd, prod
import random


def log_positions(a):
    # Exact representatives of log_3(a) mod 1 via their positive ratios in [1, 3).
    v, e = Fraction(a), 0
    while v >= 3:
        v /= 3
        e += 1
    while v < 1:
        v *= 3
        e -= 1
    return v, e


def check_net_lifts():
    fixtures = (
        ((5, 7, 11, 11), 37**6, 41**8),
        ((13, 17, 19), 37**7, 43**13),
        ((23, 29, 31, 29), 41**10, 47**11),
        ((5, 11, 17, 31), 37**9, 37**11),
        ((5, 5, 5, 7), 41**7, 47**12),
        ((3, 5, 9, 11), 37**7, 43**13),
    )
    lifts = trivial = 0
    for factors, p, q in fixtures:
        N, H = p*q, prod(factors)
        Q, s = H, 0
        while 16*(3*Q)**2 <= N:
            Q *= 3
            s += 1
        M, T = Q*Q, Q*Q*N
        assert 16*M <= N < 144*M and gcd(M,N) == 1
        # Artificial margins corresponding to the two analytic size bounds.
        assert p > 36*H and 3**s >= 3*H
        assert T.bit_length() <= 2*N.bit_length()
        support = {}
        for included in product((0,1), repeat=len(factors)):
            h = prod(a for a, bit in zip(factors,included) if bit)
            a0, aexp = log_positions(h)
            support[a0] = (h, aexp)
        circle = sorted(support)
        circle_next = circle[1:]+[3*circle[0]]
        gap = max(r/l for l,r in zip(circle,circle_next))
        for t in (p,q):
            if t*t > N:
                continue
            # Exact representative of log_3(Z) mod 1 through Z^2.
            z2, zexp = Fraction(t*t*M,N), 0
            while z2 >= 9:
                z2 /= 9
                zexp += 1
            while z2 < 1:
                z2 *= 9
                zexp -= 1
            compatible = [r for r in circle if r*r <= z2]
            r = max(compatible) if compatible else circle[-1]
            h, h_exp = support[r]
            j = zexp-h_exp-int(not compatible)
            assert 0 <= j <= 2*s
            b = h*3**j
            assert M%b == 0
            u,v = (M//b)*t,b*(N//t)
            assert u*v == T
            ratio = Fraction(max(u,v),min(u,v))
            assert ratio <= gap*gap
            if ratio <= 2:
                assert 1 < gcd(u,N) < N
            lifts += 1
        # For a whole-N/none-of-N block, every tested split has ratio >=16.
        for v in {1,H,3**s,Q,M}:
            assert M%v == 0
            u = T//v
            assert gcd(v,N) == 1 and gcd(u,N) == N
            assert Fraction(max(u,v),min(u,v)) >= 16
            trivial += 1
    return lifts,trivial


def conv(a,b):
    q = len(a)
    c = [0]*q
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[(i+j)%q] += ai*bj
    return c


def check_group_ring():
    # Exact group-ring form of the Fourier-squared identity.
    rng = random.Random(7765)
    rows = 0
    for q in range(2,20):
        for m in range(1,10):
            for _ in range(5):
                shifts=[rng.randrange(q) for _ in range(m)]
                counts=[1]+[0]*(q-1)
                squared=counts[:]
                for a in shifts:
                    bump=[0]*q
                    bump[0]+=1
                    bump[a]+=1
                    counts=conv(counts,bump)
                    factor=[0]*q
                    factor[0]+=2
                    factor[a]+=1
                    factor[(-a)%q]+=1
                    squared=conv(squared,factor)
                assert sum(counts)==2**m
                assert conv(counts,[counts[(-j)%q] for j in range(q)])==squared
                rows += 1
    return rows


def fifth_root_floor(x):
    lo, hi = 0, 1
    while hi**5 <= x:
        hi *= 2
    while hi-lo > 1:
        mid=(hi+lo)//2
        if mid**5 <= x:
            lo=mid
        else:
            hi=mid
    return lo


def check_constants():
    assert 7**16 < 2**45
    parameter_rows = 0
    for alpha in (Fraction(1,100),Fraction(1,7),Fraction(2,5),Fraction(49,100)):
        for n in (10**6,10**8,10**10,10**15,10**30,10**80):
            ell=fifth_root_floor(n*n)
            mf=alpha*n/(16*(ell+3))
            m=mf.numerator//mf.denominator
            assert ell**5 <= n*n < (ell+1)**5
            assert m*(ell+3) <= alpha*n/16
            # m/(32 ell^(3/2) sqrt(log(2))) < 0.005, a strict band margin
            # before the fixed additive log(2*pi/log(3)); use log(2) > 1/2.
            assert 2*(200*m)**2 < 32**2*ell**3
            if n>=10**10:
                target = Fraction(1,100000)*alpha
                # floor(target*(2n)^(3/5)), by testing rational fifth powers.
                lo = fifth_root_floor(target.numerator**5 * (2*n)**3 // target.denominator**5)
                assert (64*(lo+4)) <= m
            parameter_rows+=1
    return parameter_rows


if __name__=="__main__":
    print("PASS exact lift/all-answer guards:", *check_net_lifts())
    print("PASS exact circular autocorrelation rows:", check_group_ring())
    print("PASS exponent and height parameter rows:", check_constants())
