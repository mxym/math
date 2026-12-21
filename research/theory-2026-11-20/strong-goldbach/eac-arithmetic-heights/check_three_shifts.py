#!/usr/bin/env python3
"""Exact determinant and local-product checks for ThreeRealShifts.md."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod

from check_both_composite import factors
from check_composite_ratios import collect, multiply, zprod
from finite import require


def determinant(n, m):
    # a=m, b=1/m. t=v_j is (1-n^(-j/L))/j in the formal monomial ring.
    js = (m*m, 2*m*m, 1)
    shifts = [Q(j,m) for j in js]
    v = [{1:1/c, n**j:-1/c} for j,c in zip(js,shifts)]
    r = [{k:y/c for k,y in zprod(n,j).items()} for j,c in zip(js,shifts)]
    terms = []
    for i, j, k in permutations(range(3)):
        sign = 1 if (j-i)%3==1 else -1
        terms.extend((d, sign*2*m*x) for d,x in multiply(v[j],r[k]).items())
    det = collect(terms)
    expansion = []
    for j, diff in enumerate(((2,1),(0,2),(1,0))):
        mult = 2*m/shifts[j]
        for idx, sign in zip(diff,(1,-1)):
            expansion.extend((d, sign*mult*x) for d,x in
                             multiply(v[idx],zprod(n,js[j])).items())
    require(det==collect(expansion), ("determinant",n,m))
    return det


def test_finite():
    cases = primes = comps = 0
    for m in (2,3,5,8):
        for n in range(2,401):
            d = determinant(n,m)
            if factors(n)==(n,):
                require(not d, ("prime zero",m,n))
                primes += 1
            elif d:
                comps += 1
            cases += 1
        for q in (Q(1,3),Q(1,2),Q(2,3),Q(9,10)):
            # Exact common surrogate q for exp(-1/m).
            va = (1-q**(m*m))/m
            v2 = (1-q**(2*m*m))/(2*m)
            vb = m*(1-q)
            A,B = 2*(vb-v2), va-vb
            kappa = (1-q**(m*m))**2
            require(A*m+B*2*m==kappa==2*m*(va-v2), ("centering",m,q))
            require(A*m*va+B*2*m*v2==kappa*vb, ("prime",m,q))
    require(comps>0, "zero weight")
    print("three shifts PASS",cases,"prime zeros",primes,"nonzero composites",comps)


def test_local():
    checks = 0
    for p in (2,3,5,7,11,17):
        for N in range(p):
            if p==2 and N:
                continue
            nu = 1 if N==0 else 2
            density = Q(p-nu,p)
            projected = Q(p-1,p) if N==0 else 1-2*Q(1,p)
            require(projected==density, ("Euler roots",p,N))
            for x,y in product([Q(0),Q(1,7),Q(2,5),Q(1)],repeat=2):
                expected = sum(prob*Q(sum(not ((u and a==0) or (v and a==N))
                                           for a in range(p)),p)
                               for u,v in product([False,True],repeat=2)
                               for prob in [(1-x if u else x)*(1-y if v else y)])
                direct = sum((x if r==0 else 1)*(y if r==N else 1)
                             for r in range(p))/p
                require(expected==direct and density<=expected<=density+(x+y)/p, ("mask",p,N,x,y))
                checks += 1
    print("soft restrictions and local factors PASS",checks)


if __name__=="__main__":
    test_finite()
    test_local()
