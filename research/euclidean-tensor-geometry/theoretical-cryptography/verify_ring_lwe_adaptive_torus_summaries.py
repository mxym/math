#!/usr/bin/env python3
"""Synthetic residue/support, Fourier injection and exact transcript checks."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb
from random import Random
import mpmath as mp
from sympy import Matrix

rng=Random(19630)


def nyad(n,d):
    # z^(n-d) as a polynomial in X over F2 (z=X+1).
    return 0 if d==0 else sum((comb(n-d,j)%2)<<j for j in range(n-d+1))


def mul2(a,b,n):
    c=0
    for i in range(n):
        if a>>i&1:
            for j in range(n):
                if b>>j&1:c^=1<<((i+j)%n)
    return c


def binary():
    count=0
    for n in (1,2,4,8):
        R=list(range(1<<n))
        ideal={}
        for d in range(n+1):
            vals={mul2(nyad(n,d),x,n) for x in R}
            assert len(vals)==1<<d
            ideal[d]=vals
        for x,y in product(R,repeat=2):
            if not (x or y):continue
            j=next(d for d in range(n+1) if x in ideal[d] and y in ideal[d])
            D=1<<(j-1).bit_length()
            assert D<=2*j
            X=(1<<D)-1
            for u in (x,y):
                assert all(((u>>(h*D))&X)==(u&X) for h in range(n//D))
            wt=x.bit_count()+y.bit_count()
            assert wt==(n//D)*((x&X).bit_count()+(y&X).bit_count())
            assert wt>=n//D
            count+=1
        for D in (1,2,4,8):
            if D>n:break
            u=nyad(n,D)
            assert u.bit_count()==n//D
            assert sum(mul2(u,a,n)==0 for a in R)==1<<(n-D)
    return count


def pivots():
    attempts=0
    for D in ([[1,0,0,71]],[[10,1,1,5],[1,33,2,-8]],
              [[1,-10,100,0],[2,5,4,1],[3,0,-2,2]]):
        d=len(D); n=len(D[0])
        DD=Matrix(D)
        J=DD.rref()[1]
        assert len(J)==d
        tt=mp.mpf(".72")
        val=mp.mpf(0)
        seen=set()
        for w in product(range(-4,5),repeat=d):
            v=[sum(x*r[j] for x,r in zip(w,D)) for j in range(n)]
            b=tuple(v[j] for j in J)
            assert b not in seen
            seen.add(b)
            full=sum(x*x for x in v)
            assert full>=sum(x*x for x in b)
            val+=mp.exp(-tt*full)
            attempts+=1
        theta=mp.fsum(mp.exp(-tt*i*i) for i in range(-100,101))
        assert val<=theta**d
    return attempts


def transcripts():
    q=5
    pts=list(product(range(q),repeat=3))
    w={x:F(1,125) for x in pts}
    p={x:w[x]*(1+F(x[0]-2,10)) for x in pts}
    assert sum(p.values())==1
    def dot(a,x):return sum(b*c for b,c in zip(a,x))%q
    def rule(hist):
        if not hist:return (1,1,0)
        if len(hist)==1:return (0,1,hist[0]+1) if hist[0]%2==0 else (2,2,0)
        if len(hist)==2 and sum(hist)%2==0:return (3,2,2)
        return None
    def seq(x):
        h=();b=()
        a=rule(h)
        while a is not None:
            b+=(a,); h+=(dot(a,x),); a=rule(h)
        return b,h
    branch={}
    for x in pts:
        a,h=seq(x)
        branch.setdefault(a,set()).add(h)
    count=0
    for D in branch:
        for h in product(range(q),repeat=len(D)):
            stable=tuple(rule(h[:i]) for i in range(len(D)))==D and rule(h) is None
            V={x for x in pts if seq(x)==(D,h)}
            W={x for x in pts if stable and tuple(dot(a,x) for a in D)==h}
            assert V==W
            P=sum(p[x] for x in V); Q=sum(w[x] for x in V)
            assert F(4,5)*Q<=P<=F(6,5)*Q
            count+=1
    return count


if __name__=="__main__":
    mp.mp.dps=50
    print("PASS binary support / Fourier coordinate pivots / transcript branches =",
          binary(),pivots(),transcripts())
