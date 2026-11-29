#!/usr/bin/env python3
"""Literal finite rings for the shift and normalized-independence tests."""

from collections import Counter
from itertools import product
from random import Random

rng = Random(6137084)
INF = 10**6


def cross(a,b):
    return tuple(a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1)))


def det(a,b,c):
    return sum(x*y for x,y in zip(cross(a,b),c))


def val(a,p):
    if not a:
        return INF
    e=0
    while a%p==0:
        e+=1
        a//=p
    return e


def angle(a,b,p):
    return min(val(x,p) for x in cross(a,b))


def random_frame(p,L,count):
    # Triangular affine changes, positive-content projections, active/inactive
    # tests, coincident or distinct tangent directions, and residue-distant old points.
    for _ in range(count):
        U=(1,rng.randrange(p**L),rng.randrange(p**L))
        V0=(rng.randrange(p),rng.randrange(p**L),rng.randrange(p**L))
        W0=(rng.randrange(p),rng.randrange(p**L),rng.randrange(p**L))
        def around(d,V):
            c,x,y=V
            if d>0:
                c=1
            while x%p==y%p==0:
                x,y=rng.randrange(p**L),rng.randrange(p**L)
            return (c,c*U[1]+p**d*x,c*U[2]+p**d*y)
        b,c=rng.randrange(L+2),rng.randrange(L+2)
        B,C=around(b,V0),around(c,W0)
        if det(U,B,C):
            yield U,B,C
    # Fixed inputs giving exact nontrivial shifts, boundary and failures.
    E=(1,0,0)
    for b,c,t in product(range(L+1),range(L+1),range(L+1)):
        yield E,(1,p**b,0),(1,p**c,p**(c+t))


def check(p,L,samples):
    q=p**L
    allw=list(product(range(q),repeat=3))
    panels=shifts=nc=double=0
    for a,b,c in random_frame(p,L,samples):
        panels+=1
        x,y,z=(angle(a,b,p),angle(a,c,p),angle(b,c,p))
        D=val(det(a,b,c),p)
        cutoff=max(0,L-x,L-y)
        oracle=0
        h0,h1=Counter(),Counter()
        for w in allw:
            if not any(t%p for t in cross(a,w)):
                continue
            m0=det(a,b,w)%q==0
            m1=det(a,c,w)%q==0
            oracle+=m0 and m1
            key=tuple(t%p for t in w)
            if m0:h0[key]+=1
            if m1:h1[key]+=1
        possible=D>=L+min(x,y)
        theory=(p**(3*L)-p**(3*L-2)) if not cutoff else \
               (p**(3*L)-p**(3*L-2))//((p+1)*p**(cutoff-1))
        assert oracle== (theory if possible else 0),(a,b,c,L,p,oracle,theory)
        shifts+=bool(oracle)
        independent=sum(i*j for u,i in h0.items() for w,j in h1.items()
                        if det(a,u,w)%p)
        assert bool(independent)==(max(x,y)>=L or D==x+y)
        nc+=bool(independent)
        if independent:
            assert min(z,L)==min(x,y,L)
        # Independently measure the other anchored test with the literal
        # projected residues, not with its determinant-depth formula.
        if independent:
            g0,g1=set(),set()
            for w in allw:
                if not any(t%p for t in cross(b,w)):
                    continue
                key=tuple(t%p for t in w)
                if det(b,a,w)%q==0:g0.add(key)
                if det(b,c,w)%q==0:g1.add(key)
            backwards=any(det(b,u,w)%p for u in g0 for w in g1)
            if backwards:
                double+=1
                assert min(y,L)==min(z,L)<=min(x,L)
    return panels,shifts,nc,double


if __name__=='__main__':
    for q,L,s in ((2,1,100),(2,2,120),(3,1,120),(3,2,120),(5,1,100),(5,2,45)):
        print('literal shift / independence / double test',q,L,*check(q,L,s))
