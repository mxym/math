#!/usr/bin/env python3
"""Finite exact checks for FactorAlmostVacuumBQP.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(a,r):
    return a[0]*r,a[1]*r


def times_neg_i(a):
    return a[1],-a[0]


def norm(a):
    return a[0]**2+a[1]**2


Z=(Q(0),Q(0))


def twirl_checks():
    hits=off=0
    for q in range(2,9):
        for x in range(1<<q):
            h=x.bit_count()
            for a in range(q):
                y=x^(1<<a)
                g=y.bit_count()
                diff=g*(g-1)//2-h*(h-1)//2
                counts=Counter(j*diff%q for j in range(q))
                if diff==0:
                    assert min(h,g)==0
                    assert counts=={0:q}
                    hits+=1
                else:
                    k=gcd(q,diff)
                    # Same number of each power of a primitive
                    # (q/k)-th root, so its geometric sum is zero.
                    assert 1<=abs(diff)<q
                    assert counts=={j:k for j in range(0,q,k)}
                    assert q//k>1
                    off+=1
    return hits,off


def encode(q,logical):
    states={}
    for (a,b),z in logical.items():
        for i,j in product(range(q),repeat=2):
            x=(1<<(a*q+i))|(1<<(2*q+b*q+j))
            states[x]=scale(z,Q(1,q))
    return states


def occupations(q,states):
    P=[Q(0)]*(4*q)
    total=Q(0)
    for x,z in states.items():
        assert x.bit_count()==2
        p=norm(z)
        total+=p
        for i in range(4*q):
            if x>>i&1:
                P[i]+=p
    assert total==1 and max(P)<=Q(1,q)
    return P


def exchange(v,i,j,c,s):
    a=defaultdict(lambda:Z)
    for x,z in v.items():
        if ((x>>i)^(x>>j))&1:
            y=x^(1<<i)^(1<<j)
            a[x]=add(a[x],scale(z,c))
            a[y]=add(a[y],scale(times_neg_i(z),s))
        else:
            a[x]=add(a[x],z)
    return dict(a)


def phase(v,a,b):
    return {x:scale(z,-1 if (x>>a&1) and (x>>b&1) else 1) for x,z in v.items()}


def logical_checks():
    steps=0
    pres=0
    for q in (2,3,4,5,7):
        c,s=Q(3,5),Q(4,5)
        for v in (
           {(0,0):(Q(3,5),Q(0)),(0,1):Z,(1,0):Z,(1,1):(Q(0),Q(4,5))},
           {x:(Q(1,2),Q(0)) if x!=(1,1) else (Q(0),Q(1,2))
             for x in product((0,1),repeat=2)},
        ):
            psi=encode(q,v)
            init=occupations(q,psi)
            for a in range(q):
                psi=exchange(psi,a,q+a,c,s)
                occ=occupations(q,psi)
                assert all(occ[b]+occ[q+b]==Q(1,q) for b in range(q))
                steps+=1
            logical={x:add(scale(v[x],c),scale(times_neg_i(v[x[0]^1,x[1]]),s))
                     for x in product((0,1),repeat=2)}
            assert psi==encode(q,logical)
            occ=occupations(q,psi)
            for a,b in product(range(q),repeat=2):
                psi=phase(psi,q+a,3*q+b)
                assert occupations(q,psi)==occ
                steps+=1
            logical[1,1]=scale(logical[1,1],-1)
            assert psi==encode(q,logical)
            for rail,jump in ((0,q),(1,3*q)):
                mask=sum(1<<(jump+i) for i in range(q))
                one=sum(norm(z) for x,z in psi.items() if (x&mask).bit_count()%2)
                assert one==sum(norm(a) for x,a in logical.items() if x[rail]==1)
                pres+=1
    return steps,pres


def budget():
    tested=0
    for a,w in product(range(4,20), (1,2,3,8,17,1000)):
        q=a*a
        L=100*w*q**3
        # Use pi < 22/7, no numerical tolerances.
        t=Q(11,7*a)
        assert t*t*q*q/2 < 2*q
        assert t*q<=2*q
        assert Q(2*(w+1)*q,L)<=Q(1,q*q)
        assert Q(1,6)+Q(1,q*q)<Q(1,3)
        tested+=1
    return tested


if __name__ == "__main__":
    print("EXACT retained/removed twirl matrix edges",*twirl_checks())
    print("EXACT logical intermediate occupations/parity probabilities",*logical_checks())
    print("EXACT rational error budgets",budget())
    print("PASS")
