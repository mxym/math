#!/usr/bin/env python3
"""Relative whole-field trace merges, plus exact exterior-square identity."""
from fractions import Fraction as Q
from itertools import product,combinations
from random import Random
def rank(vv,d):
    es={}
    for vv0 in vv:
        v=list(map(Q,vv0))
        for j in sorted(es):v=[c-v[j]*w for c,w in zip(v,es[j])]
        if any(v):
            j=next(i for i,c in enumerate(v) if c);es[j]=[c/v[j] for c in v]
    return len(es)
def mat(M,t):return tuple(sum(a*b for a,b in zip(row,t)) for row in M)
def wedge(u,v): return tuple(u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(len(u)),2))
def wedge_rows(M):
    m=len(M);n=len(M[0])
    return tuple(tuple(M[i][a]*M[j][b]-M[i][b]*M[j][a]
                       for a,b in combinations(range(n),2))
                 for i,j in combinations(range(m),2))
r=Random(771)
for _ in range(200):
    M=tuple(tuple(r.randrange(-2,3) for i in range(4)) for j in range(3))
    u=tuple(r.randrange(-3,4) for i in range(4));v=tuple(r.randrange(-3,4) for i in range(4))
    assert mat(wedge_rows(M),wedge(u,v))==wedge(mat(M,u),mat(M,v))
# Classical coordinates in independent quadratic fields, including sqrt(-1)
# (the second embedding is algebraic conjugation, not absolute value).
tests=0
for p,q in product((-1,2,3,5,7),repeat=2):
    if p==q:continue
    for s,t in product(range(1,4),repeat=2):
        # Pieces at a common carrier: X=(1,s sqrt(p),0),
        # Y=(1,0,t sqrt(q)), and their conjugates. C uses coordinate 0.
        P0=(2,0,0);P1=(0,2*p*s,0)
        Q0=(2,0,0);Q1=(0,0,2*q*t)
        assert rank((P0,Q0),3)==1
        assert rank((P0,P1,Q0,Q1),3)==3
        # Independent field-coordinate derivation: trace on Q(sqrt(p))
        # sends a+b sqrt(p) to 2a, after multiplying by sqrt(p) to 2pb.
        def two_traces(vec,p):
            return tuple(tuple(2*(a if i==0 else p*b) for a,b in vec) for i in (0,1))
        assert two_traces(((1,0),(0,s),(0,0)),p)==(P0,P1)
        assert two_traces(((1,0),(0,0),(0,t)),q)==(Q0,Q1)
        tests+=1
print(f"PASS: 200 exterior identities and {tests} exact quadratic whole-span trace merges")
