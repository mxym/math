#!/usr/bin/env python3
"""Exact controls for the EAC height arguments. No assertions disabled by -O."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt
from finite import odd_primes, require, root


def margins():
    rho = Q(1001, 1000)
    require(rho * Q(41, 42) < 1, "radical margin")
    for a in [Q(11, 12), Q(23, 24), Q(17, 18), Q(29, 30)]:
        require(a < Q(41, 42), ("three labels", a))
    require(4*rho / (1 - 2*rho/3 - (rho-1)/3) < 13, "degree >= 3")
    require(999*1000 > 4008*199 + 12012, "e >= 200")
    require(Q(4008, 999) + Q(12012, 999*200) < Q(41, 10), "b < 4.1e")
    for D in range(5, 16, 2):
        # With p/S < 1/1000 and 1+4/P < 1001/1000.
        require((4 - Q(1,D) - Q(1,1000))**2 > D*Q(1001,1000)**2, D)
    require(Q(1001,1000)**2 < 3*Q(59,100)**2, "k < .59P")
    require(3**67 <= 10**32 < 3**68, "exponent cutoff")
    require(12428394 + 7163107 + 6495129 == 26086630, "root census")
    print('rational margins PASS')


def lifts():
    # For a fixed residue k modulo B, solve exactly the necessary interval
    # p^b < (S+B*k)^2 < P*p^b/B. The end points need no real arithmetic.
    visited = set()
    count = 0
    for p, e in product([3, 5, 7, 11, 13, 17, 53], [200, 201, 211, 250]):
        P = p**e
        B = P-1
        for b in range(2*e+1, (41*e-1)//10+1):
            m,s = divmod(b,e)
            S = p**s
            R = (m+1)*S-S*S-p
            k0 = R % B
            q0 = S+B*k0
            pb = p**b
            require((B*q0*q0+q0+B*p-P*pb) % (B*B) == 0, ("lift",p,e,b))
            require((B*(q0+B)**2+q0+B+B*p-P*pb) % (B*B) != 0, ("unique",p,e,b))
            first = isqrt(pb)+1
            last = isqrt((P*pb-1)//B)
            least = first + (q0-first) % (B*B)
            require(least > last, ("window",p,e,b))
            visited.add((m,S*S >= P))
            count += 1
    require(visited == {(2,False),(2,True),(3,False),(3,True),(4,False)}, visited)
    print('quadratic lift and root intervals PASS', count)


def fixed_power_series():
    # Compute the Taylor iteration by integer evaluation modulo x^i.
    # The nonprimitive exact solution from the finite search is a true fixed point.
    p, e, b, d, q = 3, 1, 7, 2, 57
    x, P = p-1, p**e
    y = 1
    for i in range(1, 1001):
        y = (p**(e+b) - (P-1)*(y**d+p)) % x**i
        require((q-y) % x**i == 0, ("power series", i))
    require(y == q, "fixed-point control")
    require(p+q**d == q+p**e*1065 == 1065+p**b == 3252, "raw candidate")
    print('fixed-point lift PASS')


def mixed():
    # Both substitution identities hold as polynomials even away from solutions.
    count = 0
    for x,y,p,b,a in product(range(2, 14),range(2, 13),[3,5,7],[1,2,3],[2,3,4]):
        P = p**b
        N = x*x+p
        F = P*x**4+(2*P*p-P+1)*x*x-x+P*p*p-(P-1)*p
        require(F-P*(N-y)*(N+y) == P*y*y-(P-1)*N-x, "moving quartic")
        require((2*x-1)**2+4*(x-y+p)-1-4*p**a == 4*(N-y-p**a), "square")
        require(F > 0, "off divisor")
        count += 1
    # Large number of labels, the zero-weight position, and extremal reciprocal sums.
    for length in [2,3,4]:
        for ds in combinations(range(2,24),length):
            if any(gcd(u,v)>1 for u,v in combinations(ds,2)):
                continue
            w = [Q(1,d) for d in ds]
            if length == 2:
                require(sum(w) <= Q(5,6), ds)
            if length == 3:
                require(2*min(w)+Q(1,2) <= Q(9,10), ds)
            if length == 4:
                require(sum(sorted(w)[:2])+Q(1,2) <= Q(9,10), ds)
    print('one mixed row identities PASS', count)


def root_and_sieve():
    trial = [j for j in range(3,10001,2) if all(j%d for d in range(3,isqrt(j)+1,2))]
    require(list(odd_primes(10000)) == trial, "even sieve end")
    require(list(odd_primes(9973)) == trial, "odd sieve end")
    for a,d in product([2,3,7,13,29,997,10007], [2,3,4,5,17,31,67,512]):
        for offset in [-1,0,1]:
            require(root(a**d+offset,d) == a - int(offset < 0), ("root",a,d,offset))
    # Independent double loop, including composite bases. Check the implications
    # behind the adaptive one-base search before any prime filtering.
    cells = 0
    for p,q,b,d in product(range(3,36,2),range(3,36,2),range(3,10),range(3,10)):
        for c in range((d-1)//2+1):
            D = d-c
            A = q**D-p**b
            if 0 < A and A*A < q**(d-2*c):
                require(gcd(b,D)==1, ("common exponent",p,q,b,d,c))
                require(q == root(p**b,D)+1, ("q",p,q,b,d,c))
                require(p == root(q**D-1,b), ("p",p,q,b,d,c))
                cells += 1
    require(cells > 0, "gap control")
    print('sieve, root brackets and narrow-gap controls PASS', cells)


if __name__ == '__main__':
    margins()
    lifts()
    fixed_power_series()
    mixed()
    root_and_sieve()
