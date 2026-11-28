#!/usr/bin/env python3
"""Exact polygon moves, finite-width collinear examples, and column rounding."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from random import Random
from collections import defaultdict

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def hull(V):
    V=sorted(set(V))
    if len(V)<=1:return V
    def half(W):
        H=[]
        for p in W:
            while len(H)>=2 and cross(*H[-2:],p)<=0:H.pop()
            H.append(p)
        return H
    return half(V)[:-1]+half(V[::-1])[:-1]

def check_fibres(W):
    # Enumerate each mass <= 4 and connect paths by 2- or 3-summand moves.
    total=0
    for d in range(2,5):
        A=defaultdict(list)
        for a in combinations_with_replacement(range(len(W)),d):
            key=tuple(sum(W[i][j] for i in a) for j in range(2))
            A[key].append(a)
        for L in A.values():
            if len(L)==1:continue
            total+=1
            waiting=[L[0]];left=set(L[1:])
            while waiting:
                a=waiting.pop()
                for b in tuple(left):
                    # d=4 requires at least one common factor; d<=3 direct.
                    if d<=3 or set(a)&set(b):
                        waiting.append(b);left.remove(b)
            assert not left
    return total

def null(rows,n):
    a=[list(map(Q,r)) for r in rows];piv=[]; k=0
    for j in range(n):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        z=a[k][j];a[k]=[v/z for v in a[k]]
        for i in range(len(a)):
            if i!=k and a[i][j]:
                f=a[i][j];a[i]=[x-f*y for x,y in zip(a[i],a[k])]
        piv.append(j);k+=1
    t=next(i for i in range(n) if i not in piv)
    out=[Q(0)]*n;out[t]=Q(1)
    for j,r in zip(piv,a):out[j]=-r[t]
    return out

def floating(G,x,C):
    y=x[:]
    while True:
        F=[j for j,yj in enumerate(y) if 0<yj<1]
        if not F:break
        heavy=[[r[j] for j in F] for r in G if sum(abs(r[j]) for j in F)>C]
        assert len(heavy)<len(F)
        d=null(heavy,len(F))
        t=min(((1-y[j])/u if u>0 else -y[j]/u) for j,u in zip(F,d) if u)
        for j,u in zip(F,d):y[j]+=t*u
        assert all(0<=t<=1 for t in y)
    assert all(abs(sum(v*(a-b) for v,a,b in zip(r,x,y)))<=C for r in G)
    return y

def check_rounding(W,rng):
    dic={}
    moves=[]
    for d in (2,3):
        for f in combinations_with_replacement(range(len(W)),d):
            key=d, *[sum(W[j][a] for j in f) for a in (0,1)]
            if key in dic:
                a=[0]*len(W)
                for j in f:a[j]+=1
                for j in dic[key]:a[j]-=1
                assert sum(abs(z) for z in a)<=6
                moves.append(a)
            else:dic[key]=f
    if not moves:return 0
    # Retain a small dispersed subset; the discrepancy bound is column-wise.
    m=rng.sample(moves,min(45,len(moves)))
    for j in range(3):
        M=list(map(list,zip(*m)))
        x=[Q(rng.randrange(1,19),19) for _ in m]
        y=floating(M,x,6)
        z=[sum(v*c for v,c in zip(row,y)) for row in M]
        assert not sum(z)
        for a in [0,1]:assert not sum(w*pt[a] for w,pt in zip(z,W))
    return 3


def check_wide(rng):
    from math import comb
    total=0
    for D,period in product(range(5),(1,2,3,5)):
        K=256*(D+1)
        R0=2*(K+D)*period
        weights=[sum((-1)**j*comb(K+j-1,j)*(-1)**(j-a)*comb(j,a)
                     for j in range(a,D+1)) for a in range(D+1)]
        assert sum(weights)==1
        for _ in range(20):
            R=[R0+rng.randrange(500),R0*rng.randrange(1,70)]
            u=[rng.randrange(-57*r,57*r+1) for r in R]
            v=[period*round(Q(-x,K*period)) for x in u]
            B=[tuple(x+(K+i)*y for x,y in zip(u,v)) for i in range(D+1)]
            assert all(all(abs(x)<r and (x-y)%period==0
                           for x,r,y in zip(w,R,u)) for w in B)
            for d in range(D+1):
                for a in range(d+1):
                    assert sum(c*x**a*y**(d-a) for c,(x,y) in zip(weights,B))==u[0]**a*u[1]**(d-a)
            total+=1
    return total

def main():
    rng=Random(173)
    square=list(product(range(-2,3),repeat=2))
    windows=[]
    while len(windows)<26:
        H=hull(rng.sample(square,rng.randrange(3,8)))
        if len(H)<3:continue
        W=[q for q in square if all(cross(a,b,q)>=0 for a,b in zip(H,H[1:]+H[:1]))]
        windows.append(W)
    windows.extend([[(i,2*i) for i in range(n)] for n in (2,3,4,5)])
    cf=sum(check_fibres(W) for W in windows)
    cr=sum(check_rounding(W,rng) for W in windows)
    ct=check_wide(rng)
    print(len(windows),"planar windows;",cf,"connected low-mass fibres;",cr,"rounding trials;",ct,"wide phase-preserving interpolations PASS")

if __name__=="__main__":main()
