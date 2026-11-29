#!/usr/bin/env python3
"""Exact, small checks for a PSD split and positive annealing/correction.
Not a Gaussian sampler and not a test of the asymptotic Fourier claim.
"""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import random

def tr(A):
    return list(map(list,zip(*A)))

def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in tr(B)] for row in A]

def sub(A,B):
    return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]

def ident(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]

def inverse(A):
    n=len(A)
    T=[list(map(F,row))+z for row,z in zip(A,ident(n))]
    for i in range(n):
        r=next((r for r in range(i,n) if T[r][i]),None)
        if r is None:
            return None
        T[i],T[r]=T[r],T[i]
        p=T[i][i]
        T[i]=[z/p for z in T[i]]
        for j in range(n):
            if j!=i:
                q=T[j][i]
                T[j]=[a-q*b for a,b in zip(T[j],T[i])]
    return [row[n:] for row in T]

def rank_psd(A):
    A=[list(map(F,row)) for row in A]
    assert A==tr(A)
    n=len(A)
    rank=0
    for i in range(n):
        p=A[i][i]
        assert p>=0
        if p==0:
            assert all(A[i][j]==0 for j in range(i,n))
        else:
            rank+=1
            for j in range(i+1,n):
                for k in range(i+1,n):
                    A[j][k]-=A[j][i]*A[i][k]/p
    return rank

def schur_splits():
    rng=random.Random(19072026)
    checked=0
    for n in range(2,7):
        for a in range(1,n+1):
            for k in range(1,a+1):
                for _ in range(13):
                    C=[[F(rng.randint(-4,4),rng.randint(1,5)) for _ in range(a)]
                       for _ in range(n)]
                    if inverse(mul(tr(C),C)) is None:
                        continue
                    V=mul(C,tr(C))
                    R=[[F(rng.randint(-4,4),rng.randint(1,5)) for _ in range(k)]
                       for _ in range(n)]
                    Vr=mul(V,R)
                    Rv=mul(tr(R),Vr)
                    ri=inverse(Rv)
                    if ri is None:
                        continue
                    B=mul(mul(Vr,ri),tr(Vr))
                    G=sub(V,B)
                    assert rank_psd(B)==k
                    assert rank_psd(G)==a-k
                    assert mul(G,R)==[[0]*k for _ in range(n)]
                    checked+=1
    assert checked>500
    return checked

def anneal(scores, base, m):
    # scores[i]^m is e^{f(i)}. Temperatures have exact rational weights.
    law={1:F(1)}
    for j in range(m):
        w=[b*s**j for b,s in zip(base,scores)]
        z=sum(w)
        nxt=defaultdict(F)
        for old,p in law.items():
            for s,x in zip(scores,w):
                nxt[old*s]+=p*F(x,z)
        law=nxt
    assert sum(law.values())==1
    z=F(sum(b*s**m for b,s in zip(base,scores)),sum(base))
    assert sum(i*p for i,p in law.items())==z
    moment2=F(1)
    for j in range(m):
        moment2*=F(sum(b*s**(j+2) for b,s in zip(base,scores)),
                    sum(b*s**j for b,s in zip(base,scores)))
    assert sum(i*i*p for i,p in law.items())==moment2
    return law,z

def positive_clipping_and_grid():
    rows=0
    cliprows=0
    for m in range(1,9):
        for a,b in product(range(1,5),repeat=2):
            if a==b:
                continue
            x,za=anneal([1,2,3],[2,a,b],m)
            y,zb=anneal([1,3,4],[b,2,a],m)
            # Two equal-volume proposal cells, known positive unequal
            # external factors, and intentionally inexact outer weights.
            external=[F(a,b),F(b+2,a)]
            true=[external[0]*za,external[1]*zb]
            for qa,qb in [(F(4,5),F(5,4)),(F(9,8),F(7,8)),(F(1),F(1))]:
                outer=[qa*true[0],qb*true[1]]
                propose=[u/sum(outer) for u in outer]
                ideal=[]
                actual=[]
                for i,law in enumerate([x,y]):
                    den=2*outer[i]
                    uncut=sum(p*external[i]*s/den for s,p in law.items())
                    clipped=sum(p*min(F(1),external[i]*s/den) for s,p in law.items())
                    loss=sum(p*max(F(0),external[i]*s/den-1) for s,p in law.items())
                    assert uncut-clipped==loss
                    assert 0<clipped<=1
                    assert uncut==true[i]/den
                    if loss:
                        cliprows+=1
                        assert any(external[i]*s>den for s in law)
                    ideal.append(propose[i]*uncut)
                    actual.append(propose[i]*clipped)
                assert ideal[0]/sum(ideal)==true[0]/sum(true)
                assert sum(actual)<=sum(ideal)
                rows+=1
    assert cliprows>0
    # Pair-preserving thinning in (8); each nonempty mass is doubled.
    p=F(1,8)
    unconditional={(i,j):p**(i+j)*(1-p)**(2-i-j)
                   for i,j in product([0,1],repeat=2)}
    conditional={key:2*v for key,v in unconditional.items() if any(key)}
    conditional[(0,0)]=1-sum(conditional.values())
    assert conditional[(0,0)]>0
    for k,v in unconditional.items():
        assert (conditional[k]+(k==(0,0)))/2==v
    # The analytic proof uses these slack exponents, not decimal fits.
    assert F(32*22,7*1000)*2 < F(1,3)
    assert F(2*22,7*1000)*2 < F(1,10)
    assert F(1,1000)<F(1,500)<F(1,10)
    return rows,cliprows

if __name__=="__main__":
    print("PASS exact rational Schur spectra:",schur_splits())
    print("PASS independent ratios/cells, clips:",*positive_clipping_and_grid())
    print("PASS pair thinning and strict exponent margins")
