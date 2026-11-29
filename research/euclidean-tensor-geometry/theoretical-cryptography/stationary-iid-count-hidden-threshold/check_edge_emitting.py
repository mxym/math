#!/usr/bin/env python3
"""Independent edge-emission fixtures and the pooled/ordered transfer discrepancy."""
from fractions import Fraction as F
from math import comb,lcm
from itertools import product
import random

def dot(r,c):
    return sum(x*y for x,y in zip(r,c))
def mv(A,v):
    return [dot(r,v) for r in A]
def rm(v,A):
    return [dot(v,c) for c in zip(*A)]
def mm(A,B):
    return [rm(r,B) for r in A]
def irow(d,j):
    return [int(i==j) for i in range(d)]
def inv(A):
    d=len(A); G=[list(map(F,r+irow(d,j))) for j,r in enumerate(A)]
    for k in range(d):
        i=next(i for i in range(k,d) if G[i][k]);G[i],G[k]=G[k],G[i]
        t=G[k][k];G[k]=[x/t for x in G[k]]
        for i in range(d):
            if i!=k:
                t=G[i][k];G[i]=[a-t*b for a,b in zip(G[i],G[k])]
    return [R[d:] for R in G]

def sim(A,H,Hi):
    return mm(mm(H,A),Hi)

def model(d,p,rng):
    k=d-3
    # Full block coordinates: top scalar, v0, x, y, v2, ..., vk.
    K=[list(r) for r in zip([1]*d,*[
        [(-1 if j==d-1 else int(j==i)) for j in range(d)]
        for i in range(d-1)
    ])]
    Ki=inv(K)
    J=[[[0]*d for i in range(d)] for b in (0,1)]
    for j,b in enumerate((0,1)):
        J[j][0][-1]=J[j][1][0]=2*b-1
    J[0][2][1]=J[1][3][1]=1
    J[1][4][2]=1; J[0][4][3]=-1
    for h in range(4,d-1):
        J[0][h+1][h]=1
    # Move the internal flag by a nontrivial rational basis change.
    R=[irow(d,i) for i in range(d)]
    for i in range(1,d):
        for j in range(i+1,d):
            R[i][j]=rng.randrange(-2,3)
    Ri=inv(R)
    V=[sim(sim(X,R,Ri),K,Ki) for X in J]
    e=min(p,1-p)/(3*d*max(1,*(abs(a) for G in V for r in G for a in r)))
    B=[[[([1-p,p][b]/d)+e*x for x in r] for r in V[b]] for b in (0,1)]
    P=[[a+b for a,b in zip(r,s)] for r,s in zip(*B)]
    assert all(sum(r)==1 for r in P) and rm([F(1,d)]*d,P)==[F(1,d)]*d
    assert all(x>0 for A in B for r in A for x in r)
    L=lcm(*(x.denominator for X in B for r in X for x in r))
    return [ [[int(x*L) for x in r] for r in X] for X in B ],L,e

def probability(B,D,w):
    d=len(B[0]); v=[1]*d
    for b in reversed(w):
        v=mv(B[b],v)
    return F(sum(v),d*D**len(w))

def count_dps(B,D,p,nlim):
    d=len(B[0]); t=0; states=[[1]*d]
    for n in range(1,nlim+1):
        nxt=[[0]*d for _ in range(n+1)]
        for j,v in enumerate(states):
            for b in (0,1):
                w=rm(v,B[b])
                nxt[j+b]=[x+y for x,y in zip(nxt[j+b],w)]
        assert all(F(sum(v),d*D**n)==comb(n,j)*p**j*(1-p)**(n-j)
                   for j,v in enumerate(nxt))
        t+=len(nxt); states=nxt
    return t

if __name__=="__main__":
    rng=random.Random(119); panels=counts=words=paired=0
    for d in range(5,10):
        for p in (F(1,2),F(2,7),F(7,10)):
            B,D,e=model(d,p,rng)
            counts+=count_dps(B,D,p,d+6)
            for n in range(1,d-1):
                for w in product((0,1),repeat=n):
                    assert probability(B,D,w)==p**sum(w)*(1-p)**(n-sum(w))
                    words+=1
            c=(0,)*(d-5)
            x=(1,)+c+(1,0,1)
            y=(1,)+c+(0,1,1)
            assert len(x)==d-1 and sum(x)==sum(y)
            target=p**sum(x)*(1-p)**(len(x)-sum(x))
            assert probability(B,D,x)-target==e**(d-1)
            assert probability(B,D,y)-target==-e**(d-1)
            paired+=2;panels+=1
    print("Edge-emitting dimensions and biases / exact count coefficients / shorter words / opposite ordered defects:",
          panels,counts,words,paired)
