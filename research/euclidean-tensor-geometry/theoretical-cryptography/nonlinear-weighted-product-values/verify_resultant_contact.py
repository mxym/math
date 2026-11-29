#!/usr/bin/env python3
"""Exact reduced-series norm and contact-multiplicity controls."""
from itertools import permutations, product
from math import comb

P=1009
CAP=63
I=[1]+[0]*(CAP-1)


def mul(A,B):
    C=[0]*CAP
    for i,a in enumerate(A):
        if a:
            for j,b in enumerate(B[:CAP-i]):
                C[i+j]=(C[i+j]+a*b)%P
    return C


def add(A,B,q=1):
    return [(a+q*b)%P for a,b in zip(A,B)]


def power(A,x):
    C=I
    while x:
        if x&1:
            C=mul(A,C)
        x//=2
        if x:
            A=mul(A,A)
    return C


def lifting(F,b):
    G=[0]*CAP
    for i,a in enumerate(F):
        if i*b<CAP:
            G[i*b]=a
    return G


def weighted(label,b,tau):
    F=I
    q,e=1,1
    while q<CAP:
        for m,c in label.items():
            v=c*e
            step=q*m
            G=[0]*CAP
            for x in range((CAP-1)//step+1):
                r=(comb(v,x)*((-1)**x) if 0<=x<=v
                   else (comb(x-v-1,x) if v<0 else 0))
                G[x*step]=r%P
            F=mul(F,G)
        q*=b
        e*=tau
    return F


def det(M):
    out=[0]*CAP
    for perm in permutations(range(len(M))):
        s=(-1)**sum(perm[i]>perm[j] for i in range(len(M)) for j in range(i+1,len(M)))
        t=I
        for i,j in enumerate(perm):
            t=mul(t,M[i][j])
        out=add(out,t,s)
    return out


def norm(poly,W,tau):
    # Multiplication by poly(U) in R[U]/(U^tau-W).
    WP=[power(W,a) for a in range((len(poly)+tau)//tau+1)]
    M=[[[0]*CAP for _ in range(tau)] for __ in range(tau)]
    for col in range(tau):
        for j,rowpoly in enumerate(poly):
            k,r=divmod(col+j,tau)
            M[r][col]=add(M[r][col],mul(rowpoly,WP[k]))
    return det(M)


def eval_poly(poly,F):
    Z=[0]*CAP
    for row in reversed(poly):
        Z=add(mul(Z,F),row)
    return Z


def ord0(A):
    return next((k for k,v in enumerate(A) if v),len(A))


def pad(A):
    return A+[0]*(CAP-len(A))


def controls():
    n=verified=contact=0
    for (b,tau), label, d, trunc in product(((2,2),(3,2),(4,3),(5,4)),
            ({1:1},{1:-1,2:2}),(1,2,4),(1,3,5,7)):
        F=weighted(label,b,tau)
        G=lifting(F,b)
        pol=[[0]*CAP for _ in range(d+1)]
        pol[d]=I
        if d>1:
            pol[1]=pad([1,1,2])
        a=eval_poly(pol,F)
        pol[0]=pad([(-c)%P for c in a[:trunc+1]])
        hit=ord0(eval_poly(pol,F))
        assert hit>=trunc+1
        if b*hit>=CAP:
            continue
        z=next(v for v in range(2,P) if pow(v,tau,P)==1 and
               all(pow(v,j,P)!=1 for j in range(1,tau)))
        raw=[lifting(f,b) for f in pol]
        D=norm(raw,power(G,tau),tau)
        D2=I
        for j in range(tau):
            Gj=[x*pow(z,j,P)%P for x in G]
            D2=mul(D2,eval_poly(raw,Gj))
        assert D==D2
        q=ord0(D)
        assert q>=b*hit
        if q<CAP:
            contact+=q
            verified+=1
        n+=1
    return n,verified,contact


if __name__=="__main__":
    print("Companion norms / nonzero transformed contacts / total transformed orders:",*controls())
