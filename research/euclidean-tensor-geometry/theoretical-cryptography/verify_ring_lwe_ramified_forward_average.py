#!/usr/bin/env python3
"""Exact synthetic averaging/affine-depth checks, not a forward solver."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

import mpmath as mp

rng=Random(72200431)


def rec(t,r):
    n=len(t)
    if r==n: return prod(w[0] for w in t)
    if n==1: return sum(t[0])/2
    m=n//2
    if r>=m:
        w=[tuple(t[j][c]*t[j+m][c] for c in (0,1)) for j in range(m)]
        return rec(w,r-m)
    w=[tuple((t[j][0]*t[j+m][c]+t[j][1]*t[j+m][1-c])/2
             for c in (0,1)) for j in range(m)]
    return rec(w,r)


def prod(xs):
    p=1
    for x in xs: p*=x
    return p


def fixture(a,n,k,l):
    q=2**a
    R=list(product(range(q),repeat=n))
    zero=(0,)*n
    one=(1,)+(0,)*(n-1)
    T=((q-1,1)+(0,)*(n-2)) if n>1 else (q-2,)
    def mul(x,y):
        return tuple(sum(x[i]*y[(j-i)%n]*(1 if i<=j else -1)
                         for i in range(n))%q for j in range(n))
    def add(x,y):
        return tuple((b+c)%q for b,c in zip(x,y))
    v=one; I=[]; dep={}
    for b in range(a*n+1):
        J={mul(v,x) for x in R}
        assert len(J)==2**(a*n-b)
        if b:
            assert J<I[-1]
        I.append(J)
        for x in J: dep[x]=b
        v=mul(T,v)
    P={}; E={}
    inp=[]; row=[]
    for i in range(k):
        t=[]
        for j in range(n):
            ws=rng.choices(range(1,18),k=q)
            t.append([F(x,sum(ws)) for x in ws])
        inp.append(t)
    for i in range(l):
        t=[[F(x,23) for x in rng.choices(range(1,70),k=q)]
           for j in range(n)]
        if i%2:
            t[0]=[F(1)]*q
        row.append(t)
    matrixprod=[{x:prod(t[j][c] for j,c in enumerate(x)) for x in R}
                for t in inp]
    cont=[{x:prod(t[j][c] for j,c in enumerate(x)) for x in R}
          for t in row]
    rows={}
    for b,J in enumerate(I):
        u,r=divmod(b,n)
        for i in range(k):
            if b==a*n:
                P[i,b]=prod(w[0] for w in inp[i])
            else:
                wt=[[sum(w[x] for x in range(2**u*c,q,2**(u+1)))
                     for c in (0,1)] for w in inp[i]]
                P[i,b]=2**(n-r)*rec(wt,r)
                shift=[comb(r,j)%2 if j<=r else 0 for j in range(n)]
                fl=[(w[t],w[1-t]) for w,t in zip(wt,shift)]
                E[i,b]=2**(n-r-1)*rec(fl,r+1)
                assert E[i,b]==sum(matrixprod[i][x] for x in J-I[b+1])
            assert P[i,b]==sum(matrixprod[i][x] for x in J)
        for i in range(l):
            if b==a*n:
                rows[i,b]=cont[i][zero]
                continue
            M=2**(a-u-1)
            wt=[[sum(w[2**u*(c+2*x)] for x in range(M))/M for c in (0,1)]
                for w in row[i]]
            rows[i,b]=rec(wt,r)
            assert rows[i,b]==sum(cont[i][x] for x in J)/len(J)
    depths=[]
    for b in range(a*n):
        α=sum(prod(P[i,b+1] for i in range(j))*E[j,b]*
              prod(P[i,b] for i in range(j+1,k)) for j in range(k))
        depths.append(α)
    depths.append(prod(P[i,a*n] for i in range(k)))
    assert sum(depths)==1
    S=[(s,prod(matrixprod[j][v] for j,v in enumerate(s))) for s in product(R,repeat=k)]
    alt=defaultdict(F)
    for s,m in S:
        alt[min(dep[x] for x in s)]+=m
    assert depths==[alt[i] for i in range(len(I))]
    calc=sum(m*prod(rows[i,b] for i in range(l)) for b,m in enumerate(depths))
    direct=F(0)
    for A in product(R,repeat=k*l):
        for s,m in S:
            x=[]
            for i in range(l):
                v=zero
                for j in range(k):
                    v=add(v,mul(A[i*k+j],s[j]))
                x.append(v)
            direct+=m*prod(cont[i][v] for i,v in enumerate(x))
    assert direct/(len(R)**(k*l))==calc
    return len(I),len(R)**(k+l*k)


def scalar():
    count=0
    for M,t,z in product((1,2,4,8),("0.04",".37","1.2"),(".08",".493",".89")):
        t,z=mp.mpf(t),mp.mpf(z)
        f=lambda t,z:mp.jtheta(3,mp.pi*z,mp.exp(-t))
        for c in (0,1):
            avg=sum(f(t,z-(mp.mpf(c)/2+m)/M) for m in range(M))/M
            assert abs(avg-f(M*M*t,M*z-mp.mpf(c)/2))<mp.mpf("1e-40")
            count+=1
    return count


if __name__=="__main__":
    mp.mp.dps=46
    counts=[fixture(*t) for t in [(2,2,2,1),(2,2,1,2),(3,2,1,1),(2,4,1,1)]]
    print("PASS depths / weighted checks =",*(sum(v) for v in zip(*counts)),
          "; Gaussian scalar identities =",scalar())
