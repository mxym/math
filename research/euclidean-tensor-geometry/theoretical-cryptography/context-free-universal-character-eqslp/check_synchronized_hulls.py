#!/usr/bin/env python3
"""Strahler leaf bounds and same-path span controls."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

def leaves():
    c=0
    exact={0:1}
    for h in range(33):
        for r in range(h+1):
            assert max(exact[x] for x in exact if x<=r)==sum(comb(h,j) for j in range(r+1))
            c+=1
        nxt={0:1}
        for i,j in product(exact,repeat=2):
            rank=max(i,j)+(i==j)
            val=exact[i]+exact[j]
            nxt[rank]=max(nxt.get(rank,0),val)
        exact=nxt
    return c

def rref(A):
    a=[list(map(F,r)) for r in A]
    if not a:return ()
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r]
        d=a[r][j]
        a[r]=[x/d for x in a[r]]
        for i in range(len(a)):
            if i==r:continue
            d=a[i][j]
            a[i]=[x-d*y for x,y in zip(a[i],a[r])]
        r+=1
    return tuple(map(tuple,a[:r]))
def mul(A,v):return tuple(sum(x*y for x,y in zip(r,v)) for r in A)
def contained(L,R):return rref(list(L)+list(R))==R

def lanes():
    rng=Random(463)
    cases=paths=endpoints=tuples=0
    zero=((0,0),)
    for t in range(80):
        N=[]
        base=[(1,0),(0,1)] if t%2 else [(1,1)]
        for _ in range(5):
            def mat():
                return tuple(tuple(rng.randrange(-1,2) for j in range(2)) for i in range(2))
            if t%7==0:
                stages=[[( (1,0),(0,0) )],[( (0,0),(0,1) )]][_%2]
                stages=[stages]
            else:
                stages=[[mat() for j in range(rng.randrange(1,3))]
                        for z in range(rng.randrange(1,5))]
            S=set(base)
            B=rref(base)
            for op in stages:
                S={mul(a,v) for a,v in product(op,S)}
                B=rref([mul(a,v) for a,v in product(op,B or zero)])
            path_spans={rref(x) for x in product(S,repeat=2)}
            assert B==rref(list(S)) and B in path_spans
            assert all(contained(C,B) for C in path_spans)
            N.append(B);paths+=1;endpoints+=len(S);tuples+=len(S)**2
        if t%7==0 and base==[(1,1)]:
            assert len(set(N))==2 and len(rref([v for C in N for v in C]))==2
            assert all(len(C)==1 for C in N)    # incompatible paths do not span the plane
        cases+=1
    assert rref([(1,0),(0,1)])!=rref([(1,0)])!=rref([(0,1)])
    return cases,paths,endpoints,tuples

if __name__=="__main__":
    print("Exact Strahler height-rank bounds:",leaves())
    print("Synchronized panels / paths / endpoints / two-lane tuples:",*lanes())
