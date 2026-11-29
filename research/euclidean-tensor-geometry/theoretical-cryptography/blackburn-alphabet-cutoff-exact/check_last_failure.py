#!/usr/bin/env python3
"""Exact last-failure witnesses and limited quadratic upper controls."""
from math import comb

def score(n,q,r,H):
    a=q-r
    prev,cur=1,a
    for _ in range(2,n):
        prev,cur=cur,a*cur+H*prev
    return r*cur-H*prev

def coeff(n,q,r,H):
    a=q-r
    s=0
    for j in range(n//2+1):
        m=n-2*j
        val=comb(m+j,j)*a**m
        if m:
            val-=q*comb(m+j-1,j)*a**(m-1)
        s-=H**j*val
    return s

def blocks(n,q):
    r=q//n
    return r*(q-r)**(n-1),(r+1)*(q-r-1)**(n-1)

ends=turns=panels=0
for n in list(range(5,81))+[100,101,200,201,400,401,1000,1001]:
    R=n//2-1
    Q=(n-1)*R
    q=Q-1
    assert q//n+1==R
    L,U=blocks(n,q)
    assert U>L and score(n,q,R,1)>U and score(n,q,R,1)==coeff(n,q,R,1)
    ends+=1

for n in range(5,52):
    Q=(n-1)*(n//2-1)
    for q in range(Q,Q+3*n):
        B=max(blocks(n,q))
        # This checks every (not just rounded) r in the exact range where
        # the linear term is positive and deleting higher left layers
        # is known not to reduce the score. It is not global enumeration.
        for r in range(q//(n-1)+1,q//(n-2)+1):
            lo,hi=0,r*(q-r)
            while lo<hi:
                mid=(lo+hi)//2
                if score(n,q,r,mid+1)>score(n,q,r,mid):
                    lo=mid+1
                else:
                    hi=mid
            assert score(n,q,r,lo)<=B
            assert score(n,q,r,lo)==coeff(n,q,r,lo)
            turns+=1
        panels+=1

signs=0
for n in (64,65,128,129,256,257,512,513):
    for r in range(n//2,n//2+7):
        for k in range(1,8):
            q=(n-1)*r-k
            assert q//n==r-1
            L,U=blocks(n,q)
            assert L>U
            signs+=1

print(f"Exact last-failure witnesses / alphabet panels / complete quadratic-range checks / floor signs: {ends} / {panels} / {turns} / {signs}")
