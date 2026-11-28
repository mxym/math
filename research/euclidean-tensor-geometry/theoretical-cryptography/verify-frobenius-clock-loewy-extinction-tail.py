#!/usr/bin/env python3
"""Exact small-ring Loewy/holding-time and Laplace partial-fraction checks."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

def mul_equal(a,b):
    out=0
    for i in range(4):
        for j in range(4):
            if a>>i&1 and b>>j&1 and not (i&j):
                out^=1<<(i|j)
    return out
def add_mixed(a,b): return (a%4+b%4)%4+4*((a//4+b//4)%4)
def mul_mixed(a,b):
    x,y=a%4,a//4
    u,v=b%4,b//4
    return (x*u)%4+4*((x*v+y*u)%4)

def core(name, add, mul, size, expected, loewy):
    R=frozenset(range(size))
    M=frozenset(r for r in R if r%2==0)
    O=frozenset([0])
    def addition(S,T):
        return frozenset(add(a,b) for a,b in product(S,T))
    def scale(a,J): return frozenset(mul(a,b) for b in J)
    ideals={O}
    for a in R:
        t=scale(a,R)
        ideals|={addition(t,J) for J in ideals}
    def star(J):
        z=O
        for a in M:
            z=addition(z,scale(a,J))
        return z
    def height(J):
        n=0
        while J!=O:
            x=star(J)
            assert len(x)<len(J)
            J=x
            n+=1
        return n
    @lru_cache(None)
    def paths(J):
        if J==O:return {():F(1)}
        qtop=len(J)//len(star(J))
        assert qtop>1 and qtop&(qtop-1)==0
        rate=qtop-1
        children=[K for K in ideals if K<J and 2*len(K)==len(J)]
        assert len(children)==rate
        ps=Counter()
        for k in children:
            for p,w in paths(k).items(): ps[(rate,)+p]+=w/rate
        assert sum(ps.values())==1
        return ps
    for J in ideals:
        assert max(p.count(1) for p in paths(J))==height(J)
    assert paths(R)=={tuple(expected):F(1)}
    assert height(R)==loewy
    print(name,'ideals / Loewy length / free-start rates:',len(ideals),height(R),list(paths(R))[0])

core('F2',int.__xor__,lambda a,b:a*b,2,[1],1)
core('Z16',lambda a,b:(a+b)%16,lambda a,b:(a*b)%16,16,[1,1,1,1],4)
core('F2[x,y]/(x^2,y^2)',int.__xor__,mul_equal,16,[1,3,1,1],3)
core('Z4[x]/(x^2)',add_mixed,mul_mixed,16,[1,3,1,1],3)

# Laplace transforms of the exact survival polynomials.
n=0
for j in range(1,100):
    s=F(j,7)
    b=s+1
    assert (1-b**-4)/s==sum(1/b**i for i in range(1,5))
    f=(1-3/(s+3)/b**3)/s
    g=F(9,8)/b+F(3,4)/b**2+F(3,2)/b**3-F(1,8)/(s+3)
    assert f==g
    n+=2
print('chain and branched exact partial-fraction tests:',n)
