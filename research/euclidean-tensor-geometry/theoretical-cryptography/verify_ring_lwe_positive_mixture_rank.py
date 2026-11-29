#!/usr/bin/env python3
"""Exact ideal collision formulas and toy finite phase cut identities."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

import mpmath as mp

rng=Random(84132)


def exact(q,k,s):
    R=list(product(range(q),repeat=2))
    Q=len(R)
    idx={v:i for i,v in enumerate(R)}
    zero=idx[(0,0)]
    add=[[idx[((a+c)%q,(b+d)%q)] for c,d in R] for a,b in R]
    mul=[[idx[((a*c-b*d)%q,(a*d+b*c)%q)] for c,d in R] for a,b in R]
    neg=[idx[((-a)%q,(-b)%q)] for a,b in R]
    vs=list(product(range(Q),repeat=k))
    ys=list(product(range(Q),repeat=s))
    blocks=Counter()
    for v in vs:
        ideal={zero}
        for x in v:
            ideal={add[a][mul[x][b]] for a in ideal for b in range(Q)}
        blocks[tuple(sorted(ideal))]+=1
    rows=list(product(range(Q),repeat=k))
    maps={}
    for a in rows:
        tmp=[]
        for v in vs:
            x=zero
            for y,t in zip(a,v):x=add[x][mul[y][t]]
            tmp.append(x)
        maps[a]=tmp
    count=0
    for mask in (False,True):
        K={y:((1+sum(y))*(2+sum(x*x for x in y)) if not mask or sum(y)%3 else 0) for y in ys}
        S1=defaultdict(int);S2=0
        for A in product(rows,repeat=s):
            P=defaultdict(int)
            for shifts in zip(*(maps[a] for a in A)):
                for x in ys:
                    y=tuple(add[a][b] for a,b in zip(x,shifts))
                    P[y]+=K[x]
            for y,p in P.items():
                S1[y]+=p
                S2+=p*p
            count+=len(P)
        alpha=Q**(k*s)
        M1={y:F(0) for y in ys};M2=F(0)
        for I,NI in blocks.items():
            cv=defaultdict(int)
            proj={}
            for y in ys:
                x=tuple(min(add[a][b] for b in I) for a in y)
                proj[y]=x
                cv[x]+=K[y]
            M2+=F(NI,len(I)**s)*sum(v*v for v in cv.values())
            for y in ys:
                M1[y]+=F(NI,len(I)**s)*cv[proj[y]]
        assert all(F(S1[y],alpha)==M1[y] for y in ys)
        assert F(S2,alpha*len(vs))==M2
    return len(blocks),count


def H(S):
    return -sum(p*mp.log(p) for p in S.values() if p>0)


def marg(T,S):
    R=defaultdict(mp.mpf)
    for x,p in T.items():R[tuple(x[i] for i in S)]+=p
    return R


def cond(T,A,B):
    return H(marg(T,tuple(A)+tuple(B)))-H(marg(T,B))


def phased():
    checks=0
    for _ in range(18):
        q=3
        p={}
        for i in (0,1):
            h=[mp.mpf(rng.randrange(1,20)) for j in range(q)]
            p[i]=[x/sum(h) for x in h]
        T=defaultdict(mp.mpf)
        for s,a,b,x,y in product(range(q),(0,1),(0,1),range(q),range(q)):
            T[a,(x+s)%q,b,(y+s)%q]+=p[a][x]*p[b][y]/(4*q)
        uv=(0,2)
        J=cond(T,(1,),uv)+cond(T,(3,),uv)-cond(T,(1,3),uv)
        I=H(marg(T,(0,1)))+H(marg(T,(2,3)))-H(T)
        assert abs(J-I)<mp.mpf("1e-43")
        W=defaultdict(mp.mpf)
        for a,p0 in marg(T,(0,1)).items():
            for b,p1 in marg(T,(2,3)).items():W[a+b]=p0*p1
        delta=sum(abs(w-W[x]) for x,w in T.items())/2
        assert 0<delta<mp.mpf(".5")
        hb=-delta*mp.log(delta)-(1-delta)*mp.log(1-delta)
        assert I<=2*delta*2*mp.log(q)+3*hb
        checks+=1
    return checks


def margins():
    c=0
    for a,s,k,H in product(range(1,9),range(1,8),range(1,9),range(21)):
        if k>=a+s:continue
        C=F(20-H,20)
        b=F(k)
        z=min(a*C,b)+min(s*C,b)-min((a+s)*C,b)
        assert (z>0)==((a+s)*C>b)
        c+=1
    return c


if __name__=="__main__":
    mp.mp.dps=50
    print("PASS exact ideals / phase cuts / margin grid =",
          [exact(q,k,s) for q,k,s in ((3,1,2),(3,2,1),(5,1,1))],phased(),margins())
