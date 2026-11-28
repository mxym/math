#!/usr/bin/env python3
"""Twisted rational diagonal profiles via tensor moments, compared to raw fibres."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter
rng=Random(8276)
def determinant(M):
    M=[list(map(Q,row)) for row in M];n=len(M);x=Q(1)
    for j in range(n):
        choices=[i for i in range(j,n) if M[i][j]]
        if not choices:return Q(0)
        k=choices[0]
        if k!=j:M[k],M[j]=M[j],M[k];x=-x
        p=M[j][j];x*=p
        for i in range(j+1,n):
            a=M[i][j]/p
            if a:M[i]=[c-a*d for c,d in zip(M[i],M[j])]
    return x
def solve(M,b):
    d=determinant(M)
    assert d
    return [determinant([[b[i] if k==j else z for k,z in enumerate(row)] for i,row in enumerate(M)])/d for j in range(len(b))]
def horner(p,x):
    y=Q(0)
    for a in reversed(p):y=y*x+a
    return y
def direct_hist(choices,w):
    counts=Counter()
    for sel in product(*choices):
        p=[Q(1)]*len(w)
        for a in sel:p=[u*v for u,v in zip(p,a)]
        counts[sum(a*b for a,b in zip(w,p))]+=1
    return counts
def tensor_moments(choices,w,j):
    total=0
    for ix in product(range(len(w)),repeat=j):
        t=Q(1)
        for i in ix:t*=w[i]
        for aa in choices:
            s=0
            for a in aa:
                p=Q(1)
                for i in ix:p*=a[i]
                s+=p
            t*=s
        total+=t
    return total
panels=excess=0
for t in range(32):
    # Bound the tiny fixture sizes, keeping rational/negative values
    # and algebraically identical labels with independent run counts.
    n=1+(t%2)
    choices=[[tuple(Q(rng.randrange(-1,2),rng.choice((1,2))) for _ in range(2))
               for _ in range(2)] for j in range(n)]
    w=(1,Q(-2,3)); counts=direct_hist(choices,w); cache={}
    def mom(j):
        if j not in cache:cache[j]=tensor_moments(choices,w,j)
        return cache[j]
    D=1
    while determinant([[mom(i+j) for j in range(D+1)] for i in range(D+1)]):
        assert len(counts)>D;excess+=1;D*=2
    r=max(k for k in range(1,D+1) if determinant([[mom(i+j) for j in range(k)] for i in range(k)]))
    p=solve([[mom(i+j) for j in range(r)] for i in range(r)],[-mom(i+r) for i in range(r)])+[Q(1)]
    roots=list(counts) # exact finite oracle only for checking
    assert r==len(roots) and all(not horner(p,x) for x in roots)
    assert solve([[x**i for x in roots] for i in range(r)],[mom(i) for i in range(r)])==[counts[x] for x in roots]
    panels+=1
print(f"PASS: {panels} exact tensor-moment distributions and {excess} certified support excess decisions")
