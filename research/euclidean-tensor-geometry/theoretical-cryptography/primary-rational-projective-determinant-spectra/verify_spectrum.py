#!/usr/bin/env python3
"""Independent primary combinatorics, local prime witnesses, and dyadic norm."""
from itertools import combinations_with_replacement, product
from math import isqrt,gcd

def isprime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def subgroup_savings():
    types=0
    paired=0
    for r in range(9):
        for asc in combinations_with_replacement(range(1,6),r):
            e=tuple(reversed(asc))
            maxima=e[1::2]
            best=0
            for f in product(*(range(z+1) for z in maxima)):
                if tuple(sorted(f,reverse=True))!=f:continue
                best=max(best,1+sum(f)-max(f) if any(f) else 0)
                paired+=1
            B=1+sum(e[3::2]) if len(e)>=2 else 0
            assert best==B and B<=sum(e)//2
            types+=1
    return types,paired

def galois_cost():
    count=0
    for p in (2,3,5,7):
        for m in range(1,5):
            N=p**m
            units=[u for u in range(1,N) if gcd(u,N)==1]
            for ell in range(1,m+1):
                n=p**ell
                fixed=[u for u in units if (u*u-u)%n==0]
                assert all(u%n==1 for u in fixed)
                assert len(units)==len(fixed)*((p-1)*p**(ell-1))
                count+=len(units)
    return count

def local_fixtures():
    z=0
    for p,l,qs in [(3,2,((487,29348569),(1459,56016847))),
                   (2,2,((97,43457),(193,37057)))]:
        n=p**l; M=p**(2*l+1)
        assert len(set(sum(qs,())))==4
        for x,y in qs:
            assert isprime(x) and isprime(y)
            assert x%M==y%M==1 and y%x==1
            assert pow(x,(y-1)//n,y)==1 # n-th power, n|y-1
            z+=1
        # All four full paired exponents are e_i=2 in the notation.
        L=8
        assert ((n-n//p)*n*n)==(p-1)*p**(L-3)
    return z

def dyadic_norm():
    z=0
    for t in range(2,9):
        for f in range(1,t+1):
            n=1<<f
            N=1<<(t+f)
            powers={1+j*(1<<t) for j in range(n)}
            gen=1+(1<<t)
            g=1;genpow=set()
            for _ in range(n):
                genpow.add(g);g=g*gen%N
            assert g==1 and powers==genpow
            e=(sum(powers)%N)//n
            assert e==(1+(1<<(t-1))*(n-1))%(1<<t) and e%2==1
            z+=1
    return z

def main():
    types,pairs=subgroup_savings()
    units=galois_cost()
    Z=local_fixtures()
    norms=dyadic_norm()
    # Independent Frobenius basis test: for the cubic elementary image,
    # allowed dimensions are exactly all multiples of 3 except 3.
    A={6*x+9*y for x,y in product(range(30),repeat=2) if 0<6*x+9*y<=100}
    assert A==set(range(6,101,3))
    print(f"type spectrum: {types} types, {pairs} paired divisor profiles, {units} exact power congruences")
    print(f"explicit tame prime pairs: {Z}; exact dyadic cyclic norm panels: {norms}; cubic dimensions through 100: {len(A)}")

if __name__=="__main__":
    main()
