#!/usr/bin/env python3
"""Finite exact consistency checks for the known systematic forward quotient."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import sqrt
from random import Random


def mul(a,b,q):
    n=len(a)
    v=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[(i+j)%n]+=x*y*(1 if i+j<n else -1)
    return tuple(x%q for x in v)


def ideal_fibers():
    count=0
    for q in (3,5,9,15):
        R=tuple(product(range(q),repeat=2))
        for v in R:
            C=Counter(mul(a,v,q) for a in R)
            K=len(C)
            assert set(C.values())=={len(R)//K}
            assert all(F(C.get(x,0),len(R))==(F(1,K) if x in C else 0) for x in R)
            count+=len(R)
    return count


def exact_tv(q,ell):
    rng=Random(119)
    checks=0
    ideals=[d for d in range(2,q+1) if q%d==0]
    # R=Z/q; the quotient by ideal (d) has d elements.
    for _ in range(50):
        A=list(product(range(q),repeat=ell))
        coeffs=[tuple(rng.randrange(1,7) for _ in range(q)) for _ in range(ell)]
        weights={}
        for z in A:
            a=F(1)
            for i in range(ell):
                a*=F(coeffs[i][z[i]],sum(coeffs[i]))
            weights[z]=a
        proj={}
        for d in ideals:
            C=Counter()
            for z,p in weights.items():
                C[tuple(x%d for x in z)]+=p
            proj[d]=C
        all_tv=[]
        for b in product(range(q),repeat=ell-1):
            image=Counter()
            for z,p in weights.items():
                y=tuple((z[i+1]-b[i]*z[0])%q for i in range(ell-1))
                image[y]+=p
            assert len(image)==q**(ell-1)
            all_tv.append(sum(abs(m-F(1,q**(ell-1))) for m in image.values())/2)
        for G in (2,3,4,7):
            BM=sum(p for z,p in weights.items()
                   if any(proj[d][tuple(x%d for x in z)]>F(G,d**(ell-1))
                          for d in ideals))
            BP=sum(p for z,p in weights.items()
                   if any(proj[d][tuple(x%d for x in z)]>F(1,G*d**(ell-1))
                          for d in ideals))
            assert min(all_tv)>=BM-F(len(ideals),G)
            assert float(sum(all_tv)/len(all_tv)-BP)<=0.5*sqrt(len(ideals)/G)+1e-14
            checks+=len(all_tv)
    return checks


def rem(z,q,h):
    L=list(z)
    for i in range(len(z)-1,2*h-1,-1):
        x=L[i]%q
        L[i-h]=(L[i-h]-4*x)%q
        L[i-2*h]=(L[i-2*h]+x)%q
    return tuple(x%q for x in L[:2*h])


def compatible_blocks():
    rng=Random(3917)
    checks=0
    for h in (1,2,4,8,16):
        for q in (3,9):
            for _ in range(30):
                z=tuple(rng.randrange(q) for i in range(4*h))
                a=rem(z,q,h)
                assert tuple(a[j::h] for j in range(h))==tuple(rem(z[j::h],q,1) for j in range(h))
                checks+=1
    return checks


if __name__=="__main__":
    print("PASS systematic ideal fibers:",ideal_fibers())
    print("PASS abstract scalar-module TV sandwiches:",sum(exact_tv(q,l) for q,l in ((3,2),(3,3),(9,2))))
    print("PASS substituted composite coefficient blocks:",compatible_blocks())
