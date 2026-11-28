#!/usr/bin/env python3
"""Exact trace-of-module tests in Q(i,sqrt(2)) over Q(i) and Q."""
from fractions import Fraction as Q
from itertools import product
from random import Random

N=4; one=(Q(1),Q(0),Q(0),Q(0))
def a(u):return (Q(u),Q(0),Q(0),Q(0))
def plus(x,y):return tuple(p+q for p,q in zip(x,y))
def neg(x):return tuple(-p for p in x)
def mul(x,y):
    z=[Q(0)]*N
    for i,j in product(range(N),repeat=2):
        c=(-1 if i&j&1 else 1)*(2 if i&j&2 else 1)
        z[i^j]+=c*x[i]*y[j]
    return tuple(z)
def gal(x,t):return tuple(q*(-1)**((j&t).bit_count()) for j,q in enumerate(x))
def inv(x):
    y=one
    for s in (1,2,3):y=mul(y,gal(x,s))
    n=mul(x,y)
    assert any(x) and not any(n[1:]) and n[0]
    return tuple(q/n[0] for q in y)
def trace(x,m):
    return tuple(sum(gal(x,t)[i] for t in m) for i in range(N))
def null(x):return not any(x)
unit=[tuple(Q(i==j) for i in range(N)) for j in range(N)]
def rref(vv,d):
    es={}
    for x in vv:
        v=list(x)
        for j in sorted(es):
            if not null(v[j]):v=[plus(a0,neg(mul(v[j],b))) for a0,b in zip(v,es[j])]
        if any(not null(e) for e in v):
            j=next(i for i,z in enumerate(v) if not null(z))
            g=inv(v[j]);es[j]=[mul(g,b) for b in v]
    for j in sorted(es,reverse=True):
        for i in es:
            if i<j and not null(es[i][j]):
                es[i]=[plus(b,neg(mul(es[i][j],c))) for b,c in zip(es[i],es[j])]
    return tuple(tuple(es[i]) for i in sorted(es))

rng=Random(7329); panels=0
def rand():
    return tuple(Q(rng.randrange(-2,3),rng.randrange(1,4)) for _ in range(N))
for tot in (1,2,3):
    for i in range(12):
        g1=[tuple(rand() for _ in range(tot)) for _ in range(i%3+1)]
        # Matrix of a local map over the finer field.
        L=[tuple(rand() for _ in range(tot)) for _ in range(tot)]
        def apply(v):
            return tuple(tuple(sum(mul(q,z)[k] for q,z in zip(row,v)) for k in range(N)) for row in L)
        g=[apply(v) for v in g1]
        for subgroup in ((0,2),(0,1,2,3)):
            # Deterministic trace of a whole rational-basis module.
            target=rref((tuple(trace(mul(b,x),subgroup) for x in v) for b,v in product(unit,g)),tot)
            # Independently list embeddings above the fixed base label.
            expect=rref((tuple(gal(x,p) for x in v) for p,v in product(subgroup,g)),tot)
            assert target==expect
            panels+=1
# The trace of a chosen section u=(i,1) yields only one direction,
# whereas the trace of its module spans both.
u=(unit[1],unit[0])
only=tuple(trace(x,(0,1,2,3)) for x in u)
assert len(rref([only],2))==1
assert len(rref((tuple(trace(mul(b,x),(0,1,2,3)) for x in u) for b in unit),2))==2
# An actual nonzero complex context can have vanishing unseparated C^T C.
assert plus(mul(unit[0],unit[0]),mul(unit[1],unit[1]))==a(0)
print(f"PASS: {panels} exact relative-trace module images and two complex cancellation controls")
