#!/usr/bin/env python3
"""Rational margin and congruence tests for the real-shift and product proofs."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, prod

from check_both_composite import factors
from check_moving_determinant import divisors, moebius
from finite import require


def margins():
    # Test affine bounds at both endpoints of the epsilon interval.
    for e in (Q(0), Q(1,1000)):
        xi, lam = e/1000, e/100
        a, G = Q(1,2)-lam, Q(39,38)-e
        nu = G-1+4*xi
        first = -Q(3,20)*G + Q(17,20)*nu + (G-a)/4 + 2*xi
        second = -G/8 + nu + (G-a)/8 + 2*xi
        require(first<=-Q(9,10)*e and second<-Q(3,100), ("BC",e,first,second))
        require(nu<Q(27,1000) and 2*a-1+4*xi==-16*xi, ("type II", e))
    h = Q(27,1000)
    bound = [2*h-Q(1,10), Q(12,100)+Q(1,4)+3*h/2-Q(499,1000),
             h-Q(6,100),2*h-Q(6,100),2*h-Q(1,10)]
    require(max(bound[:2])<-Q(4,100) and max(bound[2:])<0, bound)
    require(Q(39,38)-Q(1,2)==Q(10,19), "corner")
    print("affine exponents PASS", list(map(str,bound)))


def collisions():
    cases = nonunits = 0
    for q in range(2,90):
        for J,H in [(6,3),(4,8),(13,12),(30,32)]:
            values = Counter()
            products = Counter()
            for j in range(J,2*J):
                if gcd(j,q)>1:
                    continue
                for h in range(H,2*H):
                    nonunits += gcd(h,q)>1
                    values[(h*pow(j,-1,q))%q] += 1
                    products[h*j%q] += 1
            require(sum(c*c for c in values.values())==sum(c*c for c in products.values()),
                    ("collisions",q,J,H))
            cases += 1
    require(nonunits>0, nonunits)
    print("crossed product collisions PASS",cases,"nonunit frequency entries",nonunits)


def double_mobius():
    count = 0
    for U in (1,2,5,10,20,50):
        for n in range(1,901):
            total = 2*moebius(n)*(n<=U)
            for i in divisors(n):
                for j in divisors(n//i):
                    total += moebius(i)*moebius(j)*((min(i,j)>U)-(max(i,j)<=U))
            require(total==moebius(n), ("identity",U,n))
            count += 1
    print("two-factor Mobius identity PASS",count)


def distribution():
    count = 0
    # Use an additive integer symbol for log p for an exact functional test.
    def length(n):
        return sum((p+3) for i in divisors(n) if i>1 and len(factors(i))==1
                   for p in factors(i))
    logs = [length(j) for j in range(501)]
    for n in range(2,300):
        for r in range(2,60):
            if gcd(n,r)!=1:
                continue
            moments = [0,0,0]
            for d in divisors(n):
                for e in divisors(r):
                    m = moebius(d)*moebius(e)
                    y = logs[d]+logs[e]
                    moments[0] += m
                    moments[1] += m*y
                    moments[2] += m*y*y
            marks = [factors(j)[0]+3 if len(factors(j))==1 else 0 for j in (n,r)]
            require(moments==[0,0,2*prod(marks)], ("jets",n,r))
            if moebius(n)*moebius(r):
                pol = Counter()
                for d in divisors(n):
                    for e in divisors(r):
                        pol[logs[d]+logs[e]] += moebius(d)*moebius(e)
                sign = (-1)**(len(factors(n))+len(factors(r)))
                require(all(v==sign*pol[logs[n]+logs[r]-k] for k,v in pol.items()), ("reflection",n,r))
            count += 1
    print("distribution jets and squarefree reflections PASS",count)


if __name__=="__main__":
    margins()
    collisions()
    double_mobius()
    distribution()
