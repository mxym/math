#!/usr/bin/env python3
"""Finite checks of class products and truncated observation fibres."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

PRIMES=(2,3,5,7,11,13,17,19,23,29)

def valuations(n,p):
    s=0
    while n%p==0:
        s+=1
        n//=p
    return s

def columns(A):
    return tuple(zip(*A))

def observation(A,u):
    return tuple(prod(Fraction(x)**y for x,y in zip(u,row)) for row in A)

def class_products(A,u):
    seen={}
    for c,x in zip(columns(A),u):
        if any(c):
            seen[c]=seen.get(c,1)*x
    return tuple(sorted(seen.items()))

def record(A,u,x=1):
    v=[n for c,n in zip(columns(A),u) if any(c)]
    R=[]
    for p in PRIMES:
        if p>x:
            a=tuple(valuations(n,p) for n in v)
            if sum(a)>=2:
                R.append((p,a))
    return tuple(R)

def high(u,x):
    return tuple(prod(p**valuations(n,p) for p in PRIMES if p>x) for n in u)

def low(n,x):
    return prod(p**valuations(n,p) for p in PRIMES if p<=x)

def panels():
    tests=[
        (((1,-1),),(11,17)),
        (((1,2,3),),(7,11,13)),
        (((1,1,0),(0,1,1)),(8,9,10)),
        (((1,0),(0,1)),(11,13)),
        (((1,1,0),),(7,9,13)),
        (((1,1,-1,0),(0,0,2,0)),(3,5,7,11))]
    result=[]
    for A,H in tests:
        U=list(product(*(range(1,h+1) for h in H)))
        obs={u:observation(A,u) for u in U}
        rr=Counter(obs.values())
        pp=Counter(class_products(A,u) for u in U)
        coarse={}
        for u in U:
            p=class_products(A,u)
            key=obs[u],record(A,u)
            assert coarse.setdefault(key,p)==p
            assert rr[obs[u]]>=pp[p]
        # For fixed Y, the conditional probabilities of the class products add
        # to one because the P-fibres partition its raw fibre.
        for y,n in rr.items():
            keys={class_products(A,u) for u in U if obs[u]==y}
            assert sum(Fraction(pp[p],n) for p in keys)==1
        check=[]
        dist=all(any(c) for c in columns(A)) and len(set(columns(A)))==len(H)
        if dist:
            for x in (2,3,5,11):
                E={}
                P={}
                r1=Counter()
                r2=Counter()
                for u in U:
                    y=obs[u]
                    e=record(A,u,x)
                    p=high(u,x)
                    assert E.setdefault((y,e),p)==p
                    assert P.setdefault((y,p),e)==e
                    r1[(y,e)]+=1
                    r2[(y,p)]+=1
                for u in U:
                    assert r1[(obs[u],record(A,u,x))]==r2[(obs[u],high(u,x))]
                check.append((len(r1),max(r1.values())))
        result.append((H,len(U),len(rr),max(rr.values()),len(coarse),check))
    return result

if __name__=="__main__":
    print("finite monomial panels, observation sizes and truncated fibre counts:",panels())
