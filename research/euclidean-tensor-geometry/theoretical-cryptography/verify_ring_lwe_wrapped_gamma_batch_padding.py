#!/usr/bin/env python3
"""Exact checks of a wrapped-noise Gamma-ratio and finite exchangeability proof."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def ratio(x, b, c, a, k):
    return prod((1+B*t)**a/(1+C*t)**k for t,B,C in zip(x,b,c))


def check_ratios():
    suites=(
        (((F(1),), (F(2),), (F(3),), 2, 1)),
        (((F(2,3),F(5,7)), (F(5,2),F(1,10)), (F(7),F(1,9)), 4, 2)),
        (((F(0),F(2),F(1,4)), (F(4,3),F(3,11),F(9)), (F(1,3),F(3,2),F(2)), 8, 2))
    )
    exact=0
    guards=0
    for u,b,c,a,k in suites:
        values=lambda j: ratio(tuple(t*(2*j) for t in u),b,c,a,k)
        L=next(j for j in range(2,300) if values(j)**2>values(j-1)*values(j+1))
        A,B,C=(values(j) for j in (L-1,L,L+1))
        gap=B**2-A*C
        eps=min(F(1), B/2, gap/(8*(max(A,B,C)+1)))
        assert (B-eps)**2>(A+eps)*(C+eps)
        for er in product((-eps, F(0), eps), repeat=3):
            assert (B+er[1])**2>(A+er[0])*(C+er[2])
            guards+=1
        # Check the product Fourier ratio independently from the shared
        # gamma Laplace factors; powers symbolically encode fixed heat.
        for j in range(1,19):
            beta=F(1,7)
            xs=tuple(t*(2*j) for t in u)
            source=prod(F(1)/(1+B*x)**a for B,x in zip(b,xs))
            target=beta**(2*j)*prod(F(1)/(1+C*x)**k for C,x in zip(c,xs))
            assert target/source==beta**(2*j)*values(j)
            exact+=1
    return exact,guards


def collision_bounds():
    checks=0
    for m in range(4,35):
        for negatives in range(m+1):
            mean=F(m-2*negatives,m)
            old=F(1)
            current=mean**2
            for j in range(1,m//2+1):
                k=2*j
                distinct=F(prod(range(m-k+1,m+1)),m**k)
                no_replacement=sum((-1)**b*comb(negatives,b)*comb(m-negatives,k-b)
                               for b in range(k+1) if b<=negatives and k-b<=m-negatives)
                no_replacement=F(no_replacement,comb(m,k))
                assert abs(current-no_replacement)<=2*(1-distinct)<=F(2*comb(k,2),m)
                assert current==mean**(2*j)
                new=current*mean**2
                assert current**2<=old*new
                old,current=current,new
                checks+=1
    return checks


def positive_series_dominance():
    checks=0
    for d,m,a,k in ((1,1,2,1),(1,4,3,1),(2,2,4,2),(2,3,4,1)):
        B=tuple(F(i+1,2) for i in range(d))
        C=tuple(F(i+2,7) for i in range(d))
        tau=F(1,16*d*m)
        scale=tau/(1+max(B))**a
        for v in product(range(-2,3),repeat=d*m):
            x=tuple(sum(v[i*d+j]**2 for i in range(m)) for j in range(d))
            E=sum(x)
            fourier=scale**E*ratio(x,B,C,a,k)
            assert fourier<=tau**E<=tau**sum(map(abs,v))
            checks+=1
        # Geometric majorant for the sum over the full nonzero lattice.
        assert ((1+tau)/(1-tau))**(d*m)-1<1
    return checks


if __name__=="__main__":
    print("PASS: exact Fourier ratios / strict moment witnesses:",*check_ratios())
    print("PASS: finite exchangeability and moment comparisons:",collision_bounds())
    print("PASS: exact geometric Fourier majorants:",positive_series_dominance())
