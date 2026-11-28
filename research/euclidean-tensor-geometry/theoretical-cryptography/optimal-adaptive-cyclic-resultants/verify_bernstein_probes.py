#!/usr/bin/env python3
"""Prove small exact probe systems ECT via positive polynomial certificates."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb,prod

def plus(a,b,sgn=1):
    c=a.copy()
    for i,v in b.items():
        c[i]=c.get(i,0)+sgn*v
        if not c[i]: del c[i]
    return c

def times(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():
            c[i+j]=c.get(i+j,0)+x*y
    return {i:x for i,x in c.items() if x}

@lru_cache(None)
def deriv_numerators(c,k,n):
    # Apply -k*w*d/dw to the rational function (1+(c-1)w)/(1-w).
    out=[]; p={0:1}
    if c!=1: p[1]=c-1
    for j in range(n):
        e=n-j-1
        q=times(p,{i:comb(e,i)*(-1)**i for i in range(e+1)})
        out.append({k*i:x for i,x in q.items()})
        raw={i-1:i*x for i,x in p.items() if i}
        q=plus(times(raw,{0:1,1:-1}),{i:(j+1)*x for i,x in p.items()})
        p={i+1:-k*x for i,x in q.items()}
    return tuple(out)

@lru_cache(None)
def wronskian(c,kt):
    r=len(kt); cols=[deriv_numerators(c,k,r) for k in kt]
    D={0:{0:1}}
    for i in range(r):
        nxt={}
        for M,p in D.items():
            for j in range(r):
                if M & (1<<j): continue
                leaf=M|(1<<j)
                sg=(-1)**((M>>(j+1)).bit_count())
                nxt[leaf]=plus(nxt.get(leaf,{}),times(p,cols[j][i]),sg)
        D=nxt
    return D[(1<<r)-1]

def cert(p,hi):
    if not p: return False
    shift=min(p); degree=max(p)-shift
    sg=(1 if p[shift]>0 else -1)
    u,v=hi.as_integer_ratio()
    # z^(-shift)P(z) at z=u*y/(v*(1+y)); multiply by v^D*(1+y)^D.
    coeffs=[0]*(degree+1)
    for j,t in p.items():
        j-=shift
        X=t*sg*u**j*v**(degree-j)
        for k in range(j,degree+1):
            coeffs[k]+=X*comb(degree-j,k-j)
    return all(x>=0 for x in coeffs) and coeffs[0]>0

how_many=0
choices=[]
for d,hi in ((3,Fraction(1,3)),(3,Fraction(2,3)),(4,Fraction(1,3)),
              (4,Fraction(1,2)),(5,Fraction(1,3)),(5,Fraction(1,2))):
    selected=None
    for K in (3,4,5,6,8,10,12,16,20):
        ks=((d-2)*K,1,2,*range(K,(d-2)*K,K))
        if all(cert(wronskian(c,ks[:r]),hi) for c in (1,2) for r in range(1,d+1)):
            selected=tuple(sorted(ks));break
    assert selected,(d,hi)
    choices.append((d,hi,selected))
    how_many+=2*d
print("exact Bernstein Wronskians",how_many,[(d,str(x),ks) for d,x,ks in choices])

def observe(roots,k,reciprocal):
    if reciprocal:
        return prod((x**k-1)**2/x**k for x in roots)
    return prod(x**k-1 for x in roots)

count=0
for d,hi,ks in choices:
    # Repeated roots are allowed. Vary all positive rational samples whose
    # logarithms lie in the proven ECT interval for these moderate indices.
    roots=[(1/hi)+Fraction(j,4) for j in range(8)]
    for c in (False,True):
        cloud={}
        for xs in combinations_with_replacement(roots,d):
            out=tuple(observe(xs,k,c) for k in ks)
            assert out not in cloud or cloud[out]==xs
            cloud[out]=xs
        count+=len(cloud)
print("exact nonreciprocal and reciprocal positive-root tuples",count)
