#!/usr/bin/env python3
"""Exact checks solely of synthetic polynomial and finite-field identities."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod
from random import Random


def norm2(poly):
    return sum(v*v*prod(factorial(a) for a in k) for k,v in poly.items())


def times_trace(poly):
    out=defaultdict(int)
    for k,v in poly.items():
        for i in range(len(k)):
            out[k[:i]+(k[i]+1,)+k[i+1:]]+=v
    return out


def trace_derivative(poly):
    out=defaultdict(int)
    for k,v in poly.items():
        for i,e in enumerate(k):
            if e:
                out[k[:i]+(e-1,)+k[i+1:]]+=v*e
    return out


def gaussian_moments():
    rng=Random(7)
    count=0
    for r in range(2,10):
        norm={(1,)*r:1}
        assert norm2(times_trace(norm))==2*r and norm2(trace_derivative(norm))==r
        for _ in range(40):
            p={tuple(rng.randrange(3) for _ in range(r)):rng.randrange(-5,6)
               for _ in range(16)}
            assert norm2(times_trace(p))-r*norm2(p)==norm2(trace_derivative(p))
            count+=1
    return count


def rotate(n,p,u,x):
    z=[0]*n
    for i,a in enumerate(x):
        j=(u*i)%(2*n)
        z[j%n]=(a if j<n else -a)%p
    return z


def rank_mod(p,a):
    if not a:
        return 0
    a=[list(r) for r in a]
    y=0
    for x in range(len(a[0])):
        i=next((j for j in range(y,len(a)) if a[j][x]%p),None)
        if i is None:
            continue
        a[y],a[i]=a[i],a[y]
        c=pow(a[y][x],-1,p)
        for j in range(y+1,len(a)):
            b=(a[j][x]*c)%p
            if b:
                a[j]=[(v-b*u)%p for u,v in zip(a[y],a[j])]
        y+=1
        if y==len(a):
            break
    return y


def conv_add(base,p,b,fs):
    for f in fs:
        zz=defaultdict(Fraction)
        q=Fraction(1,p**(b*f))
        for j,x in base.items():
            zz[j]+=x*q
            zz[j+f]+=x*(1-q)
        base=zz
    return base


def crt_ranks():
    count=0
    for n,p,H,orbit_degrees in (
        (2,5,(1,3),(1,1)),            # C2, split CRT
        (4,3,(1,3,5,7),(1,1,1,1)),    # Klein group, nonsplit ring
        (8,3,(1,5,9,13),(1,1,2)),     # C4, a nonsplit H-character orbit
        (8,3,(1,9),(1,1)),            # C2, four regular copies
    ):
        assert len(H)==sum(orbit_degrees)
        expect=conv_add({0:Fraction(1)},p,n//len(H),orbit_degrees)
        actual=Counter()
        for x in product(range(p),repeat=n):
            actual[rank_mod(p,[rotate(n,p,u,x) for u in H])]+=1
            count+=1
        assert actual=={k:w*p**n for k,w in expect.items()}
    return count


def comps(n,k,prefix=()):
    if n==1:
        yield prefix+(k,)
    else:
        for j in range(k+1):
            yield from comps(n-1,k-j,prefix+(j,))


def ram2(L,a):
    return (L if a%(2*L)==0 else -L) if a%L==0 else 0


def blocks(n,k,w):
    ans=(1+(-1)**((k-w)%2))*comb(n+k-1,k)
    L=2
    while L<=n:
        if k%L==0:
            ans+=ram2(L,k-w)*comb(n//L+k//L-1,k//L)
        L*=2
    assert ans>=0 and ans%(2*n)==0
    return ans//(2*n)


def polynomial_counts():
    count=0
    for n,kmax in ((2,12),(4,12),(8,10),(16,5)):
        for k in range(kmax+1):
            hist=Counter()
            for e in comps(n,k):
                hist[sum((2*j+1)*a for j,a in enumerate(e))%(2*n)]+=1
                count+=1
            assert sum(hist.values())==comb(n+k-1,k)
            assert [hist[w] for w in range(2*n)]==[blocks(n,k,w) for w in range(2*n)]
            if k and k%2:
                assert all(hist[w]==comb(n+k-1,k)//n for w in range(1,2*n,2))
            if k==2:
                assert hist[0]==n//2
    return count


if __name__=="__main__":
    print("PASS: exact complex Gaussian derivative moment identities:",gaussian_moments())
    print("PASS: illustrative finite CRT orbit-rank laws:",crt_ranks())
    print("PASS: exact formal monomial multiplicities:",polynomial_counts())
