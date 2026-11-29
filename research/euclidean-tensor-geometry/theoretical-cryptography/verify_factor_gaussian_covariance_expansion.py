#!/usr/bin/env python3
"""Small exact covariance cut bounds, parity ranks, and product convolution."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random
from verify_factor_gaussian_covariance_tree_reconstruction import (
    O,ONE,rotate,cov,pf,
)

if not __debug__:
    raise RuntimeError("run without -O")


def had(N):
    return [[Q((-1)**((i&j).bit_count())) for j in range(N)] for i in range(N)]


def covariance_example(N):
    O=had(N)
    s=Q(1,2**((N.bit_length()-1)//2))
    G=[[Q(0)]*(2*N) for _ in range(2*N)]
    assert all(sum(s*s*x*y for x,y in zip(u,v))==(i==j)
               for i,u in enumerate(O) for j,v in enumerate(O))
    for i,j in product(range(N),repeat=2):
        G[2*i][2*j+1]=s*O[i][j]
        G[2*j+1][2*i]=-s*O[i][j]
    return G


def cov_state(rng,n,scale):
    v=[O]*(1<<n); v[rng.randrange(len(v))]=ONE
    for _ in range(9*n):
        i,j=rng.sample(range(2*n),2)
        v=rotate(v,i,j)
    C,Z=cov(v,n)
    return [[-scale*C[i][j][1] for j in range(2*n)] for i in range(2*n)]


def inds(s):
    while s:
        b=s&-s
        yield b.bit_length()-1
        s^=b


def char(G,s):
    M=[2*j+k for j in inds(s) for k in range(2)]
    p=pf([[(G[i][j],Q(0)) for j in M] for i in M])
    assert p[1]==0
    return (-1)**(len(M)//2)*p[0]


def cut_test(G):
    N=len(G)//2
    t=[2-sum(G[2*i+k][j]**2 for k in range(2) for j in range(2*N))
       for i in range(N)]
    assert all(v>=0 for v in t)
    W=[[sum(G[2*i+k][2*j+l]**2 for k,l in product(range(2),repeat=2))
        for j in range(N)] for i in range(N)]
    tests=0
    for S in range(1<<N):
        m=set(inds(S))
        cut=sum(W[i][j] for i in m for j in range(N) if j not in m)
        v=[2*i+k for i in m for k in range(2)]
        D=Q(len(v))-sum(G[i][j]**2 for i in v for j in v)
        assert D==cut+sum(t[i] for i in m)
        p=char(G,S)
        assert p*p<=1/(1+D/2)
        tests+=1
    return tests


def span(A):
    D={}
    for u in A:
        while u:
            j=u.bit_length()
            if j not in D:
                D[j]=u;break
            u^=D[j]
    return D


def contrasts(labels,parts):
    W=[];chosen=[]
    for B in parts:
        used=set()
        for i,j in combinations(B,2):
            if i in used or j in used:
                continue
            d=labels[i]^labels[j]
            if len(span(W+[d]))>len(W):
                W.append(d);used.update((i,j));chosen.append((i,j))
    R=len(span([labels[i]^labels[j] for B in parts for i,j in combinations(B,2)]))
    assert 2*len(W)>=R
    r=max(labels,default=0).bit_length()
    for u in range(1<<r):
        w=[(a&u).bit_count()&1 for a in labels]
        lower=sum(w[i]^w[j] for i,j in chosen)
        minority=sum(min(sum(w[i] for i in B),len(B)-sum(w[i] for i in B)) for B in parts)
        assert lower<=minority
    return 1<<r


def select(G,S):
    J=[2*i+j for i in S for j in range(2)]
    return [[G[i][j] for j in J] for i in J]


def dist(G,labels,r):
    R=1<<r
    c=[char(G,sum(((u&w).bit_count()&1)<<j for j,w in enumerate(labels)))
       for u in range(R)]
    p=[sum((-1)**((u&b).bit_count())*v for u,v in enumerate(c))/R for b in range(R)]
    assert all(x>=0 for x in p) and sum(p)==1
    return p


def conv(A,B):
    return [sum(x*B[i^j] for j,x in enumerate(A)) for i in range(len(A))]


def rank(A):
    A=[list(r) for r in A]
    at=0
    for j in range(len(A[0])):
        i=next((i for i in range(at,len(A)) if A[i][j]),None)
        if i is None:continue
        A[at],A[i]=A[i],A[at]
        w=A[at][j]
        for i in range(at+1,len(A)):
            if A[i][j]:
                a=A[i][j]/w
                A[i]=[x-a*y for x,y in zip(A[i],A[at])]
        at+=1
    return at


def main():
    rng=Random(960363)
    c=md=plans=0
    for n in range(2,6):
        for scal in [Q(1),Q(2,3),Q(0)]:
            G=cov_state(rng,n,scal)
            c+=cut_test(G)
            lab=[rng.randrange(8) for _ in range(n)]
            dist(G,lab,3);plans+=1
    for _ in range(100):
        blocks=[[],[],[]]
        weights=[rng.randrange(64) for _ in range(10)]
        for j in range(len(weights)):blocks[rng.randrange(3)].append(j)
        md+=contrasts(weights,blocks)
    G=covariance_example(4)
    assert cut_test(G)==16
    for n in (4,16):
        G=covariance_example(n)
        assert rank([row[n:] for row in G[:n]])==n
        for p in range(n):
            for q in range(p):
                assert sum(G[2*p+i][2*q+j]**2 for i,j in product(range(2),repeat=2))==Q(2,n)
    G0=cov_state(rng,3,Q(1))
    G1=cov_state(rng,2,Q(2,3))
    H=[r+[Q(0)]*4 for r in G0]+[[Q(0)]*6+r for r in G1]
    for _ in range(25):
        labs=[rng.randrange(16) for _ in range(5)]
        assert dist(H,labs,4)==conv(dist(G0,labs[:3],4),dist(G1,labs[3:],4))
    print("PASS rational cut tests=%d, syndrome distributions=%d, contrast words=%d, product laws=25"
          %(c+16,plans,md))


if __name__=="__main__":
    main()
