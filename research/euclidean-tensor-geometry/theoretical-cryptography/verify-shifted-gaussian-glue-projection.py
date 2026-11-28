#!/usr/bin/env python3
"""Finite checks for exact shifted Gaussian projection and the sparse glue test."""
from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd,lcm
from random import Random

def frac(x):return x%1

def vector_add(a,b):return tuple(frac(x+y) for x,y in zip(a,b))

def multiset(x):
    return Counter(frac(s*t) for t in x for s in (1,-1))

def closure(gs,r):
    z=(F(0),)*r
    group={z};stack=[z]
    while stack:
        g=stack.pop()
        for h in gs:
            v=vector_add(g,h)
            if v not in group:group.add(v);stack.append(v)
    return group

def direct(x,gs):
    m=multiset(x)
    return all(multiset(vector_add(x,h))==m for h in closure(gs,len(x)))

def divide(poly,den):
    p=list(poly); q=[F(0)]*max(0,(len(p)-len(den)+1))
    while p and not p[-1]:p.pop()
    while len(p)>=len(den):
        i=len(p)-len(den); x=p[-1]/den[-1];q[i]=x
        for j,t in enumerate(den):p[i+j]-=x*t
        while p and not p[-1]:p.pop()
    return tuple(q),tuple(p)

@lru_cache(None)
def cyclo(d):
    p=(F(-1),)+(F(0),)*(d-1)+(F(1),)
    for h in range(1,d):
        if d%h:continue
        p,rem=divide(p,cyclo(h));assert not rem
    return p

def compressed(x,gs):
    r=len(x); atoms=set(multiset(x))
    proj=tuple(tuple(frac(g[i]) for g in gs) for i in range(r))
    sizes=tuple(lcm(*(u.denominator for u in chi)) for chi in proj)
    if any(d>len(atoms) for d in sizes):return False
    for d,t in zip(sizes,x):
        if any(frac(s*(t+F(k,d))) not in atoms for k in range(d) for s in (1,-1)):return False
    for y in atoms:
        coeff=defaultdict(lambda: defaultdict(F))
        for d,t,chi in zip(sizes,x,proj):
            for a in (frac(y-t),frac(-y-t)):
                if (a*d).denominator!=1:continue
                for k in range(1,d):
                    key=tuple(frac(k*u) for u in chi)
                    assert any(key)
                    dd=d//gcd(k,d)
                    assert lcm(*(u.denominator for u in key))==dd
                    coeff[key][int(frac(-a*k)*dd)]+=F(1,d)
        for key,idx in coeff.items():
            d=lcm(*(u.denominator for u in key))
            if divide(tuple(idx[i] for i in range(d)),cyclo(d))[1]:return False
    return True

def random_decisions():
    rng=Random(733405110)
    n=cases_true=0
    for r in range(1,6):
        for den in (2,3,4,6,8,12):
            for rep in range(40):
                k=rng.randrange(4)
                gs=[tuple(F(rng.randrange(den),den) for _ in range(r)) for _ in range(k)]
                x=tuple(F(rng.randrange(2*den),2*den) for _ in range(r))
                a,b=compressed(x,gs),direct(x,gs)
                assert a==b,(x,gs)
                n+=1;cases_true+=a
    r=64
    gs=[tuple(F(i==j,2) for i in range(r)) for j in range(r)]
    assert compressed((F(1,4),)*r,gs)
    assert not compressed((F(0),)+(F(1,4),)*(r-1),gs)
    return n,cases_true

def diagonal_witnesses():
    examples=small=0
    for n in range(2,17):
        minimum=n if n%2 else n//2
        if n%2:x=tuple(F(i,n) for i in range(n))
        else:x=tuple(F(1,2*n)+F(2*i,n) for i in range(n//2))
        gs=[(F(1,n),)*minimum]
        assert len(x)==minimum and direct(x,gs) and compressed(x,gs)
        examples+=1
        if n>6:continue
        for r in range(1,minimum):
            gs=[(F(1,n),)*r]
            for x in combinations_with_replacement(tuple(F(i,2*n) for i in range(2*n)),r):
                assert not direct(x,gs)
                small+=1
    return examples,small

def phase_return_and_exception():
    # For the diagonal circle in the square torus, perpendicular glue coordinates are k/2 mod 1.
    c=F(1,4)-F(-1,4)
    for j in range(-20,20):
        w=F(j)+F(1,2)
        mate=-w
        assert w*w==mate*mate and frac(w*c-mate*c)==F(1,2)
    # Twice the first perpendicular increment, unlike the first itself, is in the fiber lattice.
    assert frac(F(1,2))!=0 and frac(2*F(1,2))==0
    getcontext().prec=65
    pi=D('3.1415926535897932384626433832795028841971693993751058209749445923078')
    def rho(t,s):
        return sum((-pi*(D(k)+t)**2/(s*s)).exp() for k in range(-18,19))
    x=(D(0),D('0.35'),D('0.35'))
    d=[]
    for s in (D(2),D('0.25')):
        d.append(sum((rho(t,s)/rho(t+D('0.5'),s)).ln() for t in x))
    # The displayed finite tails at the tested widths are <10^-100 in absolute mass.
    assert d[0]<D('-0.000001') and d[1]>D('0.5')
    assert multiset((F(0),F(7,20),F(7,20)))!=multiset((F(1,2),F(17,20),F(17,20)))
    return 40,len(d)

if __name__=="__main__":
    print("PASS: direct/sparse decisions (acceptances), plus a 2^64 implicit group:",*random_decisions(),flush=True)
    print("PASS: diagonal witnesses and smaller grids:",*diagonal_witnesses(),flush=True)
    print("PASS: exact first-fiber phase cancellations and exceptional endpoint signs:",*phase_return_and_exception(),flush=True)
