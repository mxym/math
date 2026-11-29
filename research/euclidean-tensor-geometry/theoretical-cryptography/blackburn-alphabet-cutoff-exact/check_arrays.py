#!/usr/bin/env python3
"""Feasible-array identities and the weighted cutoff, in exact arithmetic."""
from fractions import Fraction as Q
from random import Random

def peak(n):
    return Q((n-1)**(n-1),n**n)

def arr(n,p,S):
    a=[Q(0),1-p]; b=[Q(0),p]
    for i,z in enumerate(S,2):
        w=sum(a[j]*b[i-j] for j in range(1,i))
        a.append(w*z);b.append(w*(1-z))
    assert len(a)==n
    w=sum(a[j]*b[n-j] for j in range(1,n))
    return a,b,w

def tails(a,b,d):
    V=[Q(0)]*(2*d+1)
    for i in range(1,d+1):
        for j in range(max(1,d+1-i),d+1):
            V[i+j]+=a[i]*b[j]
    return V

rng=Random(19401)
arrays=cutoffs=overflow=skew=0
for n in range(6,22):
    for p in (Q(1,n),Q(1,n-1),Q(2,n),Q(1,2)):
        for _ in range(6):
            S=[Q(rng.randrange(7),6) for i in range(2,n)]
            a,b,w=arr(n,p,S)
            assert tails(a,b,n-1)[n]==w
            if p<=Q(1,n-1):
                assert w<=p*(1-p)**(n-1);skew+=1
            for k in range(1,min(5,(n-2)//2)+1):
                d=n-k-1; E=tails(a,b,d)
                g=E[n] if n<len(E) else Q(0)
                F=sum(E)
                assert F<=peak(d+1)
                assert w<=(1-p)*F+p*g
                assert g*g<=Q(48,n*n*(k+1))
                cutoffs+=1
            for x in (Q(1),Q(1)+Q(1,n),Q(1)+Q(2,n)):
                L=sum(a[i]*x**i for i in range(1,n))
                R=sum(b[i]*x**i for i in range(1,n))
                e=sum(a[i]*b[j]*x**(i+j) for i in range(1,n) for j in range(n+1-i,n))
                assert (1-L)*(1-R)==1-x+w*x**n+e
                assert e/x**n>=b[n-1]*sum(a[i]*x**(i-1) for i in range(2,n))
                overflow+=1
            arrays+=1
print(f"Feasible arrays / weighted cutoffs / overflow evaluations / skew panels: {arrays} / {cutoffs} / {overflow} / {skew}")
