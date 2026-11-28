#!/usr/bin/env python3
"""Large additive exact supports with explicit small centroid distributions."""
from fractions import Fraction as Q
from math import isqrt
def compress(atoms,ext_variance,tau):
    B={}
    for x,w in atoms:
        n=x*x+ext_variance
        j=0
        if n:
            while n<Q(4)**j:j-=1
            while n>=Q(4)**(j+1):j+=1
        else:j=None
        l=B.setdefault(j,[])
        for a in l:
            if j is None or (x-a[0])**2<=tau*tau*Q(4)**j:
                a[1]+=w;a[2]+=x*w;break
        else:l.append([x,w,x*w])
    return [(t/w,w) for g in B.values() for _,w,t in g]
largest=out=0
for n in (8,16,24,32,48,64):
    m=0; q=isqrt(n)+(isqrt(n)**2<n)
    eps=Q(1,8);tau=eps/q
    digits=[2**i for i in range(n)]
    remaining=sum(x*x for x in digits)
    original=remaining
    D=[(Q(0),Q(1))]
    for x in digits:
        remaining-=x*x
        D=compress([(z+s*x,w/2) for z,w in D for s in (-1,1)],Q(remaining),tau)
        m=max(m,len(D))
    assert sum(w for _,w in D)==1 and sum(x*w for x,w in D)==0
    loss=original-sum(x*x*w for x,w in D)
    assert 0<=loss<=eps*eps*original
    assert len(D)<2**n
    largest=max(largest,m);out+=len(D)
for M in (2,3,5,100,2**256):
    p=Q(1,16*M**4)
    old2=Q(1)+p*p*(2*M*M+M**4)
    assert M**4*p==Q(1,16)
    assert 1+(2*M*M+M**4)*p<4
    target=(1+p*p*M*M)
    bad=1+M*M
    assert (bad-target)**2>M*M*old2
    assert M**4*(1-p*p)>(bad-target)**2
print(f"PASS: six scalable centroid laws through 2^64 exact atoms, peak {largest} stored atoms, {out} final atoms in total, and five stale-seed controls")
