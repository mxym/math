#!/usr/bin/env python3
"""Check radical-fibre product truncation on exact integral panels."""
from functools import reduce
from itertools import product
from random import Random

def eye(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def matrix(n,f):
    return tuple(tuple(f(i,j) for j in range(n)) for i in range(n))

def mm(A,B):
    n=len(A)
    return matrix(n,lambda i,j:sum(A[i][k]*B[k][j] for k in range(n)))

def mul(seq,n):
    return reduce(mm,seq,eye(n))

def zero(n):
    return matrix(n,lambda i,j:0)

rng=Random(19521218)
trial=0
periodic=0
excursions=0
retained=0
strict_first_last=[False,False]
# Finiteness is not assumed for these integer parameter families.
# In the underlying vertex order Q2,P,Q1, the radical is strictly triangular.
for left,right,r in product(range(1,4),range(1,4),range(3)):
    n=left+r+right
    D=max(left,right)
    for _ in range(27):
        def entry(i,j):
            if left<=i<left+r and left<=j<left+r:
                return int(i==j)
            if i<j:
                return rng.randint(-4,4)
            return 0
        seq=[matrix(n,entry) for __ in range(rng.randint(2*D+1,19))]
        x=mul(seq,n)
        assert x==mul(seq[:D]+seq[-D:],n)
        assert x==mul(seq[:n]+seq[-n:],n) if len(seq)>2*n else True
        for i in range(len(seq)):
            for j in range(i+1,len(seq)):
                # Two excursions of length >= 2: the literal path calculation
                # uses the Q-complement factors, not a cancellation assertion.
                Q=tuple(range(left))+tuple(range(left+r,n))
                b=matrix(n,lambda u,v:seq[i][u][v] if left<=u<left+r and v in Q else 0)
                c=matrix(n,lambda u,v:seq[j][u][v] if u in Q and left<=v<left+r else 0)
                q=[matrix(n,lambda u,v:A[u][v] if u in Q and v in Q else 0) for A in seq[i+1:j]]
                assert mul([b]+q+[c],n)==zero(n)
                excursions+=1
        for A in seq:
            assert mul([A]*n,n)==mul([A]*(n+1),n)
            periodic+=1
        if r:
            if x!=mul(seq[:D-1]+seq[-D:],n):
                strict_first_last[0]=True
            if x!=mul(seq[:D]+seq[-D+1:],n) if D>1 else x!=mul(seq[:D],n):
                strict_first_last[1]=True
        trial+=1
        retained+=2*D
assert all(strict_first_last)
print("periodic radical panels:", trial, periodic, excursions, retained, *map(int,strict_first_last))

# Rank-one rectangular band, arbitrarily many elements but a one-point
# semisimple image. Products genuinely need both endpoint factors.
seen=set()
for a,b in product(range(-11,12),repeat=2):
    X=((1,b,0),(0,0,0),(a,a*b,0))
    assert mm(X,X)==X
    for j in (-3,0,5):
        Y=((1,j,0),(0,0,0),(j,j*j,0))
        assert mm(X,Y)==((1,j,0),(0,0,0),(a,a*j,0))
    seen.add(X)
assert len(seen)==529
print("rectangular-band controls:",len(seen),3*len(seen))
