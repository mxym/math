#!/usr/bin/env python3
"""Exact finite algebra checks for simultaneous-degree forward cuts."""
from collections import Counter
from itertools import product
from math import comb
from random import Random


def rank(rows,q):
    a=[list(row) for row in rows]
    if not a:
        return 0
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]%q),None)
        if i is None:
            continue
        a[i],a[r]=a[r],a[i]
        s=pow(a[r][j]%q,-1,q)
        for i in range(r+1,len(a)):
            u=a[i][j]*s%q
            if u:
                for h in range(j,len(a[0])):
                    a[i][h]=(a[i][h]-u*a[r][h])%q
        r+=1
    return r


def M(a):
    n=len(a)
    return [[a[i-j] if i>=j else -a[n+i-j] for j in range(n)] for i in range(n)]


def actual(A,q):
    n=len(A[0])
    maps=[M(a) for a in A]
    blocks=[r for a in maps for r in a]
    if rank(blocks,q)<n:
        return None
    D=next(d for d in range(n) if rank([r for a in maps for r in a[d+1:]],q)<n)
    cuts=[]
    for k in range(1,n):
        cuts.append(rank([r for a in maps for r in a[:k]],q)+
                    rank([r for a in maps for r in a[k:]],q)-n)
    assert max(cuts)==cuts[n//2-1]==min(n,2*D),(A,D,cuts)
    return D


def expected(n,q,ell,D):
    g=1
    while pow(q,g,2*n)!=1:
        g*=2
    m=n//g
    Q=q**g
    b=sum(Q**j for j in range(1,ell))
    def c(j):
        return ((q**(ell*(j+1))-1-q*(q**(ell*j)-1))//(q-1)) if j>=0 else 0
    return (Q-1)**m*sum(comb(m,e)*b**e*c(D-e*g) for e in range(m+1))


def exhaustive():
    tuples=cuts=0
    rng=Random(32015)
    for n,q,ell in ((2,3,2),(2,5,3),(4,3,2)):
        R=list(product(range(q),repeat=n))
        candidates=product(R,repeat=ell)
        c=Counter()
        for A in candidates:
            d=actual(A,q)
            c[d]+=1
            tuples+=1
            cuts+=(n-1)*(d is not None)
        for D in range(n//2):
            assert sum(c[i] for i in range(D+1))==expected(n,q,ell,D),(n,q,ell,D,c)
    for n,q,ell in ((4,17,2),(4,17,3),(8,3,2),(8,5,4),(16,3,3)):
        for _ in range(100):
            A=tuple(tuple(rng.randrange(q) for _ in range(n)) for _ in range(ell))
            d=actual(A,q)
            if d is not None:
                # Add 2 times the last known block to the first, preserving group cuts.
                B=(tuple((x+2*y)%q for x,y in zip(A[0],A[-1])),)+A[1:]
                assert actual(B,q)==d
                cuts+=2*(n-1)
    return tuples,cuts


def split_boundary():
    # Enumerate attainable projective CRT directions by exact low-degree vectors,
    # explicitly allowing arbitrary directions at any vanishing place.
    n,q,D,ell=4,17,1,2
    roots=tuple(x for x in range(q) if pow(x,n,q)==q-1)
    assert len(roots)==n
    laws=set()
    witnesses=0
    for v in product(range(q),repeat=ell*(D+1)):
        p=next((a for a in v if a),0)
        if p!=1:
            continue
        witnesses+=1
        options=[]
        for x in roots:
            a=(v[0]+x*v[1])%q
            b=(v[2]+x*v[3])%q
            if a:
                options.append((b*pow(a,-1,q)%q,))
            elif b:
                options.append((q,))
            else:
                options.append(range(q+1))
        laws.update(product(*options))
    assert len(laws)*(q-1)**n==expected(n,q,ell,D)
    return witnesses,len(laws)


if __name__=="__main__":
    print("PASS finite tuples, grouped cuts, and direct counts:",exhaustive())
    print("PASS split projective zero-place completion:",split_boundary())
