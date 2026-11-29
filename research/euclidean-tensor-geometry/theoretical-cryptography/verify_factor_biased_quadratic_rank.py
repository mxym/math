#!/usr/bin/env python3
"""Exact finite checks of biased quadratic and induced alternation bounds."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random

assert __debug__

def rank(rows):
    basis={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in basis:basis[i]=x;break
            x^=basis[i]
    return len(basis)

def bits(x,n):
    return [j for j in range(n) if x>>j&1]

def rankof(a,J):
    return rank([a[j]&J for j in bits(J,len(a))])

def exposure(a,J):
    """Greedy light Schur evaluation of the selected principal form."""
    M=a.copy()
    avail=(1<<len(a))-1
    ct=steps=0
    while any(M[i]&avail for i in bits(avail,len(a))):
        i=next(i for i in bits(avail,len(a)) if M[i]&avail)
        j=bits(M[i]&avail,len(a))[0]
        steps+=1
        if not J>>i&1:avail^=1<<i;continue
        if not J>>j&1:avail^=1<<j;continue
        v,w=M[i],M[j]
        avail^=(1<<i)|(1<<j)
        for k in bits(avail,len(a)):
            if v>>k&1:M[k]^=w
            if w>>k&1:M[k]^=v
        ct+=1
    return steps,ct

def expectation(n,z,p):
    ans=Q(1)
    for i in range(n):ans*=p[i] if z>>i&1 else 1-p[i]
    return ans

rng=Random(2994112182)
sectors=cnt=cases=0
for t in range(130):
    n=rng.randrange(1,10)
    A=[0]*n;edges=[]
    for i,j in combinations(range(n),2):
        if rng.getrandbits(1):
            A[i]^=1<<j; A[j]^=1<<i
            edges.append((1<<i)|(1<<j))
    R=rank(A)
    q=[Q(rng.randint(1,7),8) for i in range(n)]
    u=min(q)**2
    distr=[Q(0)]*(1+R//2)
    for j in range(1<<n):
        st,ret=exposure(A,j)
        rr=rankof(A,j)
        assert rr==2*ret and st>=R//2
        distr[ret]+=expectation(n,j,q)
        sectors+=1
    assert sum(distr)==1
    for k in range(1,R//2+1):
        low=sum(comb(R//2,a)*u**a*(1-u)**(R//2-a) for a in range(k,R//2+1))
        assert sum(distr[k:])>=low
        cnt+=1
    p=[Q(rng.randint(1,11),12) for i in range(n)]
    delta=min(min(a,1-a) for a in p)
    ell=rng.randrange(1<<n)
    phase=lambda x: ((x&ell).bit_count()+sum((e&x)==e for e in edges))&1
    bias=sum(expectation(n,x,p)*(-1)**phase(x) for x in range(1<<n))
    assert abs(bias)<=(1-2*delta*delta)**(R//2)
    # Independent low-rank affine/Walsh factorization.
    B=[]
    for s in A:
        if rank(B+[s])>len(B):B.append(s)
    def labels(z):
        return sum(((z&b).bit_count()&1)<<i for i,b in enumerate(B))
    pre={}
    for x in range(1<<n):pre.setdefault(labels(x),x)
    vals=[phase(pre[i]) for i in range(1<<R)]
    lin=sum((phase(1<<i)^vals[labels(1<<i)])<<i for i in range(n))
    assert all(phase(z)==(vals[labels(z)]^((lin&z).bit_count()&1)) for z in range(1<<n))
    est=Q(0)
    for k in range(1<<R):
        c=Q(sum((-1)**(v^((k&i).bit_count()&1)) for i,v in enumerate(vals)),1<<R)
        v=lin
        for j in bits(k,R):v^=B[j]
        for i in bits(v,n):c*=1-2*p[i]
        est+=c
    assert est==bias
    cases+=1
print(cases,"exact biased quadratic Fourier evaluations,",sectors,"Schur sectors,",cnt,"rank-tail comparisons")
for d in [Q(1,10),Q(3,7),Q(1,2)]:
    for k in range(1,6):
        n=2*k
        p=[d]*n
        exact=sum(expectation(n,z,p)*(-1)**sum((z>>(2*j))&3==3 for j in range(k)) for z in range(1<<n))
        assert exact==(1-2*d*d)**k
print("15 sharp disjoint-edge instances PASS")
