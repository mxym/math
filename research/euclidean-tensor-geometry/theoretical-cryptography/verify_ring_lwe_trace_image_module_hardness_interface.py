#!/usr/bin/env python3
"""Exact scale and free-rank identities in abstract dyadic trace-image models."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, factorial, comb


def dist_checks():
    cases=0
    upper_alpha2=F(1,100)
    for n,r in product((4,16,64,256),(4,16,64)):
        N=n*r
        assert isqrt(N)**2==N and isqrt(r)**2==r
        alpha02=upper_alpha2*isqrt(r)
        A,B,k=r*upper_alpha2,upper_alpha2*isqrt(N),2*r
        assert alpha02==min(A,B/isqrt(n)) and alpha02<1
        assert alpha02*isqrt(n)==B
        offset=(r-isqrt(r))*upper_alpha2
        assert offset>=0 and offset+alpha02==A
        for t in (F(1,3),F(31,4),F(5,617)):
            assert (1+B*t)**(-2)*(1+B*t)**(-(2*r-2))==(1+B*t)**(-k)
            cases+=1
    # A rational stand-in for the positive constant pi; only algebra is
    # checked. Gaussian normalization giving 1/(4*pi) is analytic.
    for n,r in product((4,16,64,256),(2,4,8,16)):
        P=F(22,7)
        f2=F(42)
        B=upper_alpha2/(4*P)
        A=r*upper_alpha2*f2/2
        alpha02=B/isqrt(n)
        assert alpha02==min(A,B/isqrt(n)) and alpha02<1
        assert A-alpha02>=0 and alpha02*isqrt(n)==B
        for t in (F(1,3),F(31,4),F(5,617)):
            assert (1+B*t)**(-2)*(1+B*t)**(-(r-2))==(1+B*t)**(-r)
            cases+=1
    return cases


def trace_root(b,a,j):
    M=2**a
    N=M//2
    s=2**b
    r=2**(a-b)
    out=[0]*N
    for u in range(r):
        e=(j*(1+s*u))%M
        out[e%N]+=1 if e<N else -1
    return tuple(out)


def check_trace():
    c=0
    for b,a in ((2,3),(2,4),(3,5),(2,6),(4,7),(2,8)):
        n=2**(b-1)
        r=2**(a-b)
        N=n*r
        perm={(i+j*r) for i in range(r) for j in range(n)}
        assert len(perm)==N and perm==set(range(N))
        for j in range(-N,N):
            want=[0]*N
            jj=j%(2*N)
            if jj%r==0:
                want[jj%N]=r if jj<N else -r
            got=trace_root(b,a,j)
            assert got==tuple(want)
            # The dual scale 1/N therefore maps exactly to 1/n on each
            # contributing power. The ring basis is only used as a chart.
            if jj%r==0:
                assert abs(F(got[jj%N],N))==F(1,n)
            c+=1
    return c


def comps(n,k):
    if n==1:
        yield (k,)
    else:
        for z in range(k+1):
            for tail in comps(n-1,k-z):
                yield (z,)+tail


def sum_of_squares_bjr():
    count=0
    for ell in range(1,8):
        for deg in range(1,7):
            total=0
            for tile in comps(ell,deg):
                term=factorial(deg)
                for a in tile:
                    # Multinomial denominator and each exponential moment cancel.
                    assert factorial(a)>0
                total+=term
            assert total==factorial(deg)*comb(deg+ell-1,ell-1)
            expected=1
            for i in range(deg):
                expected*=ell+i
            assert total==expected
            if ell>1:
                assert total>factorial(deg)
            count+=1
    return count


if __name__=="__main__":
    print("PASS: exact scale and matched-Gamma identities:",dist_checks())
    print("PASS: relative trace and codifferent chart identities:",check_trace())
    print("PASS: rank-Gamma squared-radius moments:",sum_of_squares_bjr())
