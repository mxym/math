#!/usr/bin/env python3
"""Exact planar chamber remainders and compressed dual tests."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd
from random import Random

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def score(A,w,v):
    x,y=v
    return sum(t*min(i*x+j*y for i,j in C) for C,t in zip(A,w))
def rays(A):
    V={(1,0),(0,1)}
    for C in A:
        for (x,y),(a,b) in combinations(C,2):
            v=(b-y,x-a)
            if min(v)<0:
                v=tuple(-c for c in v)
            g=gcd(*v)
            if g and min(v)>=0:
                V.add(tuple(c//g for c in v))
    return sorted(V,key=lambda v:F(v[1],sum(v)))
def hull(P):
    def chain(P):
        L=[]
        for v in P:
            while len(L)>1 and det((L[-1][0]-L[-2][0],L[-1][1]-L[-2][1]),
                                  (v[0]-L[-1][0],v[1]-L[-1][1]))<=0:
                L.pop()
            L.append(v)
        return L
    P=sorted(set(P))
    return set(chain(P)+chain(P[::-1]))

rng=Random(283000)
tested=panels=dirs=0
for _ in range(42):
    D=rng.randint(2,5)
    B=2*D
    A=[]
    for k in range(2):
        U=[(rng.randint(1,D),0),(0,rng.randint(1,D))]
        U += [tuple(rng.randint(0,D) for _ in range(2)) for __ in range(2)]
        A.append(sorted(set(v for v in U if any(v))))
    w=(rng.randint(1,4),rng.randint(1,4))
    V=rays(A)
    assert max(map(sum,V))<=B
    C=set()
    D0=[v for v in product(range(2*B+1),repeat=2) if sum(v)<=2*B and score(A,w,v)>0]
    for r,s in zip(V,V[1:]):
        assert det(r,s)>0
        sub=[v for v in D0 if det(r,v)>=0 and det(v,s)>=0]
        C|=hull(sub)
    for v in product(range(1,4*B+1),repeat=2):
        r,s=next((r,s) for r,s in zip(V,V[1:]) if det(r,v)>=0 and det(v,s)>=0)
        R=int(F(det(v,s),det(r,s)))
        S=int(F(det(r,v),det(r,s)))
        b=tuple(x-R*y-S*z for x,y,z in zip(v,r,s))
        assert min(b)>=0 and sum(b)<=2*B and min(det(r,b),det(b,s))>=0
        assert score(A,w,v)==R*score(A,w,r)+S*score(A,w,s)+score(A,w,b)
        # The k-copy linear decomposition can only save canonical cost.
        used=[(a,c) for a,c in [(r,R),(s,S),(b,1)] if c and score(A,w,a)]
        assert sum(c*(sum(a)-1) for a,c in used)<=sum(v)-1
        tested+=1
    def maxima(V,b):
        return max(F(b[0]*v[0]+b[1]*v[1]+b[2]*(sum(v)-1),score(A,w,v)) for v in V)
    for __ in range(16):
        co=tuple(rng.randint(-6,6) for _ in range(3))
        assert maxima(C,co)==maxima(D0,co)
        dirs+=1
    panels+=1
print("chamber decomposition/normalization panels, remainders, directions:",panels,tested,dirs)

A=[[(2,0),(0,3)]]
w=(1,)
pts=[(a,b) for a,b in product(range(1,150),repeat=2)]
alpha=min(F(a+b-1,score(A,w,(a,b))) for a,b in pts)
crit=[(a,b) for a,b in pts if F(a+b-1,score(A,w,(a,b)))==alpha]
assert alpha==F(1,2) and crit==[(1,1)]
assert all(a+2*b-1>=score(A,w,(a,b)) for a,b in pts)
for j in range(9,12):
    h=F(j,24)
    mass=6*h-2
    assert 0<mass<1
    assert mass*F(1,2)+(1-mass)*F(1,3)==h
    assert mass*F(1,2)+(1-mass)*F(2,3)==1-h
print("cold exact dual/critical tests and target heights:",len(pts),3)
