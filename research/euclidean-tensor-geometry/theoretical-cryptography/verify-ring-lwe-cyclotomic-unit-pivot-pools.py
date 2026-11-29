#!/usr/bin/env python3
"""Exact checks on small, entirely synthetic public rings, not noisy data."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def cyclic(q):
    els=list(range(q))
    def add(a,b):
        return (a+b)%q
    def neg(a):
        return (-a)%q
    units={a for a in els if any(a*b%q==1 for b in els)}
    return els,add,neg,0,units


def quad(q):
    els=list(product(range(q),repeat=2))
    def add(a,b):
        return tuple((x+y)%q for x,y in zip(a,b))
    def neg(a):
        return tuple(-x%q for x in a)
    def mul(a,b):
        x,y=a
        z,t=b
        return ((x*z-y*t)%q,(x*t+y*z)%q)
    units={a for a in els if any(mul(a,b)==(1,0) for b in els)}
    return els,add,neg,(0,0),units


def total(A,U,add,z):
    y=z
    for i in U:
        y=add(y,A[i])
    return y


def falling(k,j):
    return prod(k-i for i in range(j))


def test_ring(ring,m,w,Qs=()):
    els,add,neg,z,units=ring
    U=list(combinations(range(m),w))
    N=len(U)
    rho=F(len(units),len(els))
    D=len(els)**m
    Acounts=Counter()
    exact=Counter()
    first=Counter()
    clip={b:Counter() for b in (1,3,5)}
    Dclip=Counter()
    mu=N*rho
    for A in product(els,repeat=m):
        valid=[(u,total(A,u,add,z)) for u in U]
        valid=[(u,x) for u,x in valid if x in units]
        c=len(valid)
        Acounts[c]+=1
        if not c:
            continue
        first[valid[0][1]]+=1
        for u,x in valid:
            aout=(x,)+tuple(v for i,v in enumerate(A) if i!=u[0])
            exact[aout]+=1
            for b in clip:
                weight=F(1,max(b,c))
                clip[b][aout]+=weight
                Dclip[b]+=weight
    assert len(first)==len(units) and len(set(first.values()))==1
    assert len(exact)==len(units)*len(els)**(m-1)
    assert set(exact.values())=={N}
    assert sum(c*a for c,a in Acounts.items())==D*mu
    assert sum(c*(c-1)*a for c,a in Acounts.items())==D*N*(N-1)*rho**2
    assert F(sum(Acounts.values())-Acounts[0],D)>=mu/(1+mu)
    for b,p in clip.items():
        s=Dclip[b]
        tv=sum(abs(F(v,s)-F(1,len(exact))) for v in p.values())/2
        target_tail=F(sum(c*a for c,a in Acounts.items() if c>b),D*mu)
        assert tv<=target_tail
        assert s/D>=mu/b*(1-target_tail)
        if b>=N:
            assert tv==0
    for j in range(1,N+1):
        fm=F(sum(falling(c,j)*a for c,a in Acounts.items()),D)
        if not Qs:
            continue
        if any(x!=2 and 2*j>x for x in Qs):
            continue
        field_upper=prod(
            (F(1,2) if x==2 else min(F(1),1-F(j,x)+F(comb(j,2),x*x)))
            for x in Qs)
        assert fm<=falling(N,j)*field_upper
    return D,len(clip)


def had(w):
    M=[[1]]
    while len(M)<w:
        M=[x+x for x in M]+[x+[-v for v in x] for x in M]
    return M


def covariance():
    r=0
    for w in (1,2,4,8,16):
        H=had(w)
        for i,a in enumerate(H):
            for j,b in enumerate(H):
                assert sum(x*y for x,y in zip(a,b))==w*(i==j)
                r+=1
        assert H[0]==[1]*w
    for w in range(2,40):
        P=[[1]*w]+[[int(i==j) for j in range(w)] for i in range(1,w)]
        G=[[sum(x*y for x,y in zip(a,b)) for b in P] for a in P]
        gap=F(1,w+1)
        M=[[F(w+1-gap)*(i==j)-G[i][j] for j in range(w)] for i in range(w)]
        assert all(M[i][j]==(w-gap)*(i==j) for i in range(1,w)
                   for j in range(1,w))
        assert M[0][0] - sum(M[0][i]**2/M[i][i] for i in range(1,w))>0
    return r


def budgets():
    z=0
    for q in (5,7,11,17,101):
        for k in range(1,(q-1)//2+1):
            base=(1-F(1,q))**k
            upper=1-F(k,q)+F(comb(k,2),q*q)
            assert base>=F(1,2)
            assert upper<=base*(1+F(k*k,q*q))
            z+=1
    for w in range(1,33):
        assert comb(2*w,w)*(2*w+1)>=4**w
        assert comb(2*w,w)<4*comb(2*w-2,w-1)
        z+=1
    for j in range(4,65):
        assert 32*F(1,8)**j<=F(1,2)**j
        assert (1-F(1,2)**j)/514>=F(1,600)
        z+=1
    return z


if __name__=="__main__":
    cases=[(cyclic(4),4,2,()),(cyclic(6),4,2,(2,3)),
           (cyclic(7),5,2,(7,)),(cyclic(7),5,3,(7,)),
           (quad(2),4,2,(2,)),(quad(3),4,2,(9,)),
           (quad(4),3,2,(2,)),(quad(5),3,2,(5,5)),
           (quad(3),4,3,(9,))]
    totals=[test_ring(*a) for a in cases]
    print("PASS public ring tuples / exact clipped-law cases:",
          sum(a for a,b in totals),sum(b for a,b in totals))
    print("PASS orthogonal Gram entries / exact budget checks:",covariance(),budgets())
