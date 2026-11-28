#!/usr/bin/env python3
"""Signed binomial moment fibres and a sharp binary shear phase fixture."""
from collections import Counter
from fractions import Fraction as F
from math import comb, isqrt, pi, sqrt


def moment(j,d):
    return tuple(comb(j,k) if j>=k else 0 for k in range(d))


def sums(weights,d):
    box=Counter({(0,)*d:1})
    for w in weights:
        prev=box;box=Counter()
        for y,c in prev.items():
            for sign in (1,-1):
                box[tuple(a+sign*b for a,b in zip(y,w))]+=c
    return box


def central(n,d):
    W=[moment(j,d) for j in range(n)]
    A=sums(W[:n//2],d)
    B=sums(W[n//2:],d)
    v=sum(c*B[tuple(-a for a in x)] for x,c in A.items())
    if d==1:
        assert v==comb(n,n//2)
    return v


def det(A):
    A=[list(map(F,r)) for r in A]
    p=F(1)
    for i in range(len(A)):
        v=A[i][i];assert v>0
        p*=v
        for j in range(i+1,len(A)):
            c=A[j][i]/v
            A[j]=[x-c*y for x,y in zip(A[j],A[i])]
    assert p.denominator==1
    return p.numerator


def gaussian(n,d):
    W=[moment(j,d) for j in range(n)]
    V=[[sum(g[i]*g[j] for g in W) for j in range(d)] for i in range(d)]
    return 2**(n+d)/((2*pi)**(d/2)*sqrt(det(V)))


counts=[]
for d in (1,2,3):
    vv=[]
    for n in (16,24,32):
        hits=central(n,d)
        assert hits>0
        # Broad finite diagnostic, not a convergence check or proof.
        assert 0.25 < hits/gaussian(n,d) < 4
        vv.append(hits)
    counts.append(vv)
print("central binary fibre counts for n=16,24,32:",counts)


def shear_overlap(n):
    if n%2:
        return 1
    count=0
    for k in range(n+1):
        y=2*k-n
        lo=k*(k-1)-n*(n-1)//2
        hi=k*(2*n-k-1)-n*(n-1)//2
        lo2=lo+n*y
        hi2=hi+n*y
        z=min(hi,hi2)-max(lo,lo2)
        assert z%2==0
        count+=max(0,z//2+1)
    return count+1


def literal_shear(n):
    if n%2:
        return 1
    P=sums([moment(j,2) for j in range(n)],2)
    plus={(y,x+n*y) for y,x in P}
    return len(plus&set(P))+int(bool(plus-set(P)))


for n in range(2,13):
    assert shear_overlap(n)==literal_shear(n)
N=(8,32,128,512)
ans=[shear_overlap(n) for n in N]
K=10**16
sqrt2=isqrt(2*K*K)
for n,z in zip(N,ans):
    low=n**3*(4*sqrt2-5*K)
    high=n**3*(4*(sqrt2+1)-5*K)
    assert max(abs(12*K*z-low),abs(12*K*z-high))<12*K*8*n*n
print("binary shear exact compatible counts at 8,32,128,512:",ans)
