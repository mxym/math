#!/usr/bin/env python3
"""Independent exact examples for local branches and coarse Markov jets."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
from sympy import Matrix, Symbol, eye, ones, zeros, Poly, expand

x=Symbol("x")
checks=0
for a in range(1,6):
    M=Matrix([[0,1],[x**a,0]])
    for n in range(2,37):
        trace=expand((M**n).trace())
        assert trace==(2*x**(a*n//2) if n%2==0 else 0)
        checks+=1
mark=0
for d in range(2,9):
    N=zeros(d)
    for k in range(d-1): N[k,k+1]=1
    M=eye(d)+x*N
    for n in (d-1,d,d+3,32):
        assert expand((M**n)[0,d-1])==comb(n,d-1)*x**(d-1)
        mark+=1
print("Splitting-zero Newton panels / invertible long-window linear contacts:",checks,mark)


def add(a,b):
    h=a.copy()
    for k,v in b.items():
        h[k]=h.get(k,0)+v
        if not h[k]: del h[k]
    return h

def scale(a,s):
    return {k:v*s for k,v in a.items() if v*s}

def mul(a,b):
    h={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            h[(i+k,j+l)]=h.get((i+k,j+l),0)+v*w
    return {k:v for k,v in h.items() if v}


def matrix_from(rows):
    return [[F(v,sum(r)) for v in r] for r in rows]


def emissions(P,ee,start,n):
    V=[{(0,0):F(1)} for i in P]
    E=[{(0,0):F(1),(1,0):u,(0,1):v} for u,v in ee]
    for _ in range(n):
        W=[]
        for i,row in enumerate(P):
            g={}
            for k,p in enumerate(row): g=add(g,scale(V[k],p))
            W.append(mul(E[i],g))
        V=W
    out={}
    for i,w in enumerate(V):
        out=add(out,scale(w,start[i]))
    return out


def dir_value(a,s):
    q={}
    for (i,j),v in a.items():
        q[i+j]=q.get(i+j,0)+v*s**j
    return {k:v for k,v in q.items() if v}


def line(P,ee,start,n,s):
    V=[[F(1)] for i in P]
    for k in range(n):
        W=[[F(0)]*(k+2) for i in P]
        for i,row in enumerate(P):
            a=ee[i][0]+s*ee[i][1]
            for j,p in enumerate(row):
                for l,v in enumerate(V[j]):
                    W[i][l]+=p*v
                    W[i][l+1]+=p*a*v
        V=W
    return {k:v for k,v in enumerate(sum(start[j]*row[k] for j,row in enumerate(V))
                                      for k in range(n+1)) if v}


rng=Random(921)
mixed=identities=0
for step in range(8):
    raw=[]
    for _ in range(2):
        d=rng.randrange(2,5)
        while True:
            P=matrix_from([[rng.randrange(1,8) for i in range(d)] for j in range(d)])
            if Matrix(P).det()!=0: break
        vv=[(F(rng.randrange(1,5),10),F(rng.randrange(1,5),10)) for i in range(d)]
        start=[F(1,d)]*d
        raw.append((P,vv,start))
    for n in range(2,10):
        dif=add(emissions(*raw[0],n),scale(emissions(*raw[1],n),-1))
        candidates=[]
        for s in (-1,0,1,2):
            zz=dir_value(dif,s)
            g=line(*raw[0],n,s); h=line(*raw[1],n,s)
            direct={k:g.get(k,0)-h.get(k,0) for k in set(g)|set(h)}
            assert zz=={k:v for k,v in direct.items() if v}
            identities+=1
        if dif:
            least=min(i+j for i,j in dif)
            for s in range(least+1):
                ss=dir_value(dif,s)
                if ss: candidates.append(min(ss))
            assert min(candidates)==least
            mixed+=1
print("Distinct-model mixed contacts / exact line specialization checks:",mixed,identities)


# Strictly positive reversible singleton instances with every mean-zero mode active.
qchecks=0
for d in range(2,6):
    L=zeros(d)
    for i in range(d-1):
        L[i,i]+=1
        L[i+1,i+1]+=1
        L[i,i+1]-=1
        L[i+1,i]-=1
    P=ones(d)/d+L/(20*d)
    assert min(P)>0 and P==P.T and P.det()!=0
    for n in (d,2*d):
        V=[ones(d,1)]
        for k in range(n):
            z=[P*v for v in V]+[zeros(d,1)]
            for j in range(len(z)-1,0,-1): z[j][0]+=z[j-1][0]
            V=z
        H=Matrix.hstack(*V)
        O=H[1:,:]-ones(d-1,1)*H[:1,:]
        assert O.rank()==d-1
        hidden=O[:,:d-1].T.nullspace()
        assert hidden and hidden[0].T*O != zeros(1,n+1)
        qchecks+=1
print("Positive reversible full cyclic rank panels:",qchecks)
