#!/usr/bin/env python3
"""Independent compressed word Hankel and commuting-count checks over finite fields."""
from itertools import combinations, product
from collections import defaultdict
from math import comb, prod
import random


def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b))%p


def mul(A,B,p):
    return [[dot(r,c,p) for c in zip(*B)] for r in A]


def mv(A,b,p):
    return [dot(r,b,p) for r in A]


def tr(A):
    return list(map(list,zip(*A)))


def make(b,bias,t,u,y,e,p):
    d=3*b+3
    end=d-2
    A=[[[0]*d for _ in range(d)] for _ in (0,1)]
    A[0][0][0],A[1][0][0]=(1-bias)%p,bias
    A[0][0][end]=A[0][1][0]=-e%p
    A[1][0][end]=A[1][1][0]=e
    for j in range(1,end):
        A[0][j][j]=t
    A[0][end][end]=A[0][end+1][end+1]=u*t%p
    A[0][end][end+1]=-y*t%p
    A[0][end+1][end]=y*t%p
    for j in range(b):
        a,x,z,c=1+3*j,2+3*j,3+3*j,4+3*j
        A[0][x][a]=A[1][z][a]=A[1][c][x]=e
        A[0][c][z]=-e%p
    return A


def basis_insert(B,v,p):
    r=list(v)
    for i,w in B:
        if r[i]:
            r=[(x-r[i]*y)%p for x,y in zip(r,w)]
    j=next((i for i,x in enumerate(r) if x),-1)
    if j<0:
        return 0
    a=pow(r[j],-1,p)
    B.append((j,[x*a%p for x in r]))
    return 1


def basis_words(A,p):
    start=[1]+[0]*(len(A[0])-1)
    Q=[((),start)]
    B=[]
    basis_insert(B,start,p)
    for w,v in Q:
        for label,M in enumerate(A):
            z=mv(M,v,p)
            if basis_insert(B,z,p):
                Q.append(((label,)+w,z))
    return Q


def calc_word(A,w,p):
    d=len(A[0])
    v=[1]+[0]*(d-1)
    for c in reversed(w):
        v=mv(A[c],v,p)
    return v[0]


def rank_panel(A,p):
    left = [(w[::-1],v) for w,v in basis_words([tr(M) for M in A],p)]
    right = basis_words(A,p)
    assert len(left)==len(right)==len(A[0])
    H=[]
    count=0
    for w,u in left:
        r=[]
        for x,v in right:
            value=calc_word(A,w+x,p)
            assert value==dot(u,v,p)
            r.append(value)
            count+=1
        assert basis_insert(H,r,p)
    return count


def no_cancellation(A,b,p,bias):
    n=2*b+2
    coeff={}
    for bits in product(range(2),repeat=n):
        counted=sum(bits)
        baseline=pow(bias,counted,p)*pow(1-bias,n-counted,p)%p
        d=(calc_word(A,bits,p)-baseline)%p
        if d:
            coeff[bits]=d
    assert len(coeff)==2**(b+2)
    panels=0
    for r in range(b):
        for cuts in combinations(range(1,n),r):
            c=(0,*cuts,n)
            value=defaultdict(int)
            for w,a in coeff.items():
                k=tuple(sum(w[i:j]) for i,j in zip(c,c[1:]))
                value[k]+=a
            assert all(x%p==0 for x in value.values())
            panels+=1
    c=(0,*(2+2*j for j in range(b)),n)
    value=defaultdict(int)
    for w,a in coeff.items():
        value[tuple(sum(w[i:j]) for i,j in zip(c,c[1:]))]+=a
    assert any(x%p for x in value.values())
    return len(coeff),panels


if __name__=="__main__":
    rng=random.Random(804)
    panels=hankel=odd=counts=0
    for p in (101,1009):
        for b in range(1,6):
            for _ in range(3):
                bias=rng.randrange(2,p-1)
                t=rng.randrange(1,p)
                u=rng.choice([v for v in range(p) if v!=1])
                y,e=[rng.randrange(1,p) for _ in range(2)]
                A=make(b,bias,t,u,y,e,p)
                hankel+=rank_panel(A,p)
                if b<=3:
                    c,r=no_cancellation(A,b,p,bias)
                    odd+=c
                    counts+=r
                panels+=1
    print("Compressed models / actual-word Hankel entries / nonzero first defects / vanishing block groupings:",
          panels,hankel,odd,counts)
