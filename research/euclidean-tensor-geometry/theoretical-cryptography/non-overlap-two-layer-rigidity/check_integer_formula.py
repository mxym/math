#!/usr/bin/env python3
"""Exact integer comparisons of quadratic candidates; no global code search."""
from math import comb

def count(n,q,r,H):
    a=q-r
    t0,t1=1,a
    for _ in range(2,n):
        t0,t1=t1,a*t1+H*t0
    return r*t1-H*t0

def direct(n,q,r,H):
    a=q-r
    out=0
    for j in range(n//2+1):
        m=n-2*j
        val=comb(m+j,j)*a**m
        if m:
            val-=q*comb(m+j-1,j)*a**(m-1)
        out-=H**j*val
    return out

def opt(n,q,r):
    lo,hi=0,r*(q-r)
    hi0=hi
    while lo<hi:
        mid=(lo+hi)//2
        if count(n,q,r,mid+1)>count(n,q,r,mid):
            lo=mid+1
        else:
            hi=mid
    s=count(n,q,r,lo)
    assert s==direct(n,q,r,lo)
    assert lo==0 or s>count(n,q,r,lo-1)
    assert lo==hi0 or s>=count(n,q,r,lo+1)
    return lo,s

alph=competitors=active=probes=0
for n in (24,32,44,61,80,115):
    for c in (12,24,40,60):
        for v in (n//4,n//2,3*n//4):
            q=c*n+v
            f,e=q//n,(q+n-1)//n
            h,z=opt(n,q,e)
            active+=int(h>0)
            best=max(f*(q-f)**(n-1),z)
            for r in range((7*q+8*n-1)//(8*n),min(q,(9*q)//(8*n)+1)):
                H,S=opt(n,q,r)
                if r<f or r>e:
                    assert S<best
                else:
                    assert S<=best
                Hmax=r*(q-r)
                for H0 in (0,H//2,H,Hmax//2,Hmax-2):
                    if 0<=H0<=Hmax-2:
                        a,b,c0=(count(n,q,r,H0+k) for k in range(3))
                        assert a+c0<2*b
                        probes+=1
                competitors+=1
            alph+=1
print(f"Linear-alphabet panels / near-centre quadratic competitors / strict second differences / nonzero second layers: {alph} / {competitors} / {probes} / {active}")
