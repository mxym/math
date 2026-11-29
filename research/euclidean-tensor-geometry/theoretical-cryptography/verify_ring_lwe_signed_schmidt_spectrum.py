#!/usr/bin/env python3
"""Exact discrete and two-phase fixtures for the supplied Schmidt calculation."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import prod
from random import Random

rng=Random(25041)


def counts(q,n,k,a,c,count,phase_count):
    slots=list(product(range(q),repeat=n))
    zero=(0,)*n
    l=a+c
    def plus(x,y):
        return tuple((u+v)%q for u,v in zip(x,y))
    def minus(x):
        return tuple((-u)%q for u in x)
    def star(x):
        return (x[0],)+tuple((-x[n-j])%q for j in range(1,n))
    def mul(x,y):
        z=[0]*n
        for i,j in product(range(n),repeat=2):
            z[(i+j)%n]+=x[i]*y[j]*(-1 if i+j>=n else 1)
        return tuple(v%q for v in z)
    def dot(x,y):
        w=zero
        for u,v in zip(x,y):
            w=plus(w,mul(u,v))
        return w
    zL=tuple(product(slots,repeat=a))
    zR=tuple(product(slots,repeat=c))
    phasesL=tuple(product(range(phase_count),repeat=a*n))
    phasesR=tuple(product(range(phase_count),repeat=c*n))
    flatL=[sum(x,()) for x in zL]
    flatR=[sum(x,()) for x in zR]
    inputs=tuple(product(slots,repeat=k))
    # p_phi is (1-lambda_phi) uniform + lambda_phi delta0;
    # if phases are uniform, the nonzero Fourier squared norm is avg lambda^2.
    ls=[F(1+j,phase_count+2) for j in range(phase_count)]
    beta=sum(x*x for x in ls)/phase_count
    p=[[L+F(1-L,q)]+[F(1-L,q)]*(q-1) for L in ls]
    ml=len(zL)*len(phasesL)
    mr=len(zR)*len(phasesR)
    def matpow(C,n):
        G=C
        for _ in range(n-1):
            G=[[sum(x*y for x,y in zip(row,col)) for col in zip(*C)] for row in G]
        return sum(row[i] for i,row in enumerate(G))
    verified=0
    for i in range(count):
        A=[[slots[rng.randrange(len(slots))] for j in range(k)] for h in range(l)]
        def image(freq,rows):
            return tuple(dot(freq,[star(A[h][j]) for h in rows]) for j in range(k))
        def buckets(freqs,rows):
            s=defaultdict(F)
            for x in freqs:
                w=beta**sum(v!=0 for v in sum(x,()))
                s[image(x,rows)] += w
            return s
        bL=buckets(zL,range(a))
        bR=buckets(zR,range(a,l))
        spec=[w*bR[tuple(minus(v) for v in x)] for x,w in bL.items()]
        shifts=[sum((dot(row,s) for row in A),()) for s in inputs]
        left=[(x,p0) for x in flatL for p0 in phasesL]
        right=[(y,p1) for y in flatR for p1 in phasesR]
        # Build the actual joint response ratio by its real forward probabilities.
        # The independent ideal labels and their Fourier transform are not used.
        C=[]
        for x,p0 in left:
            R=[]
            for y,p1 in right:
                z=x+y; ph=p0+p1
                f=sum(prod(p[j][(u-v)%q] for j,u,v in zip(ph,z,s)) for s in shifts)/len(inputs)
                R.append(f*q**(l*n))
            C.append(R)
        gram=[[sum(u*v for u,v in zip(x,y))/(ml*mr) for y in C] for x in C]
        for j in (1,2,3):
            assert matpow(gram,j)==sum((u**j for u in spec))
            verified+=1
        # L_2 mass and the contribution of zero label.
        assert sum(spec)==sum(z*z for row in C for z in row)/(ml*mr)
        v0=(zero,)*k
        assert bL[v0]>=1 and bR[v0]>=1
    return verified


def planted():
    checked=0
    for q,k in ((3,1),(3,2),(5,1)):
        matrices=list(product(range(q),repeat=2*k))
        nonzero=[x for x in product(range(q),repeat=2) if any(x)]
        for z in nonzero:
            UU=defaultdict(int)
            for M in matrices:
                H=tuple((M[2*j]*z[0]+M[2*j+1]*z[1])%q for j in range(k))
                UU[H]+=1
            assert len(UU)==q**k
            for u in product(range(q),repeat=k):
                assert UU[u]==q**k
                checked+=1
    return checked


def rate_cases():
    checked=0
    for a,c in product(range(1,7),repeat=2):
        for k in range(1,a+c):
            h=F(k,a+c)+F(1,70)
            gamma=min(a*h,k)+min(c*h,k)-k
            assert 0<gamma<=k
            checked+=1
    return checked


if __name__=="__main__":
    assert sum(1 for _ in product(range(3),repeat=2))==9
    print("PASS real forward Gram power sums / planted marginal counts / rate cases =",
          [counts(*x) for x in ((3,1,1,1,1,24,2),(3,1,2,1,2,22,1),
                               (3,2,1,1,1,18,1),(5,2,1,1,1,4,1))],
          planted(),rate_cases())
