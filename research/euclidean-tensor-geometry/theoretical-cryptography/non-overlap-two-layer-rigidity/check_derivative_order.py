#!/usr/bin/env python3
"""Exact rational coefficient and transfer checks for two-layer rigidity."""
from fractions import Fraction as Q
from random import Random

def conv(a,b,n):
    out=[Q(0)]*(n+1)
    for i,x in enumerate(a):
        if not x:
            continue
        for j,y in enumerate(b[:n+1-i]):
            if y:
                out[i+j]+=x*y
    return out

def reciprocal(a,n):
    inds=[(i,x) for i,x in enumerate(a) if x]
    r=[Q(1)]
    for j in range(1,n+1):
        r.append(sum(x*r[j-i] for i,x in inds if i<=j))
    return r

def diff(a):
    return [a[0]]+[a[i]-a[i-1] for i in range(1,len(a))]

def count(a,n):
    r=reciprocal(a,n)
    return r[-2]-r[-1]

rng=Random(61149)
cases=steps=hessians=transfers=0
for n in (13,16,20,25,32,40,51,64):
    for t in (Q(19,20),Q(1),Q(21,20)):
        p=t/n
        for _ in range(8):
            a=[Q(0)]*n
            a[1]=1-p
            for i in rng.sample(range(2,n),min(n-2,7)):
                a[i]=Q(rng.randrange(1,20),16000*n)
            assert sum(a[2:])<Q(1,100*n)
            r=reciprocal(a,n)
            sq=conv(r,r,n)
            M=diff(sq)
            W=diff(conv(sq,r,n))
            for k in range(n):
                assert M[k]-M[k+1]>=Q(1,10*n)
                steps+=1
            for i in range(2,n):
                for j in range(2,n):
                    if i+j<=n:
                        assert abs(2*W[n-i-j])<=12*n
                        hessians+=1
            h=sum(a[3:])
            a2=[Q(0)]*n
            a2[1]=a[1]
            a2[2]=a[2]+h
            assert count(a2,n)-count(a,n)>=h/(10*n)
            cases+=1
            transfers+=1
print(f"Rational panels / strict slope tests / mixed Hessian checks / transfers: {cases} / {steps} / {hessians} / {transfers}")
