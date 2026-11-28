#!/usr/bin/env python3
"""Exact rational checks for the finite jet correction map and dual geometry."""
from fractions import Fraction as F
from itertools import product
from math import prod


def mon(x, alpha):
    return prod(t**k for t,k in zip(x,alpha))


def exp_at(base,x):
    return prod(F(q)**z for q,z in zip(base,x))


def row_values(x, sites):
    d=len(x)
    out=[F(1)]+[F(x[i]*x[j]) for i in range(d) for j in range(i,d)]
    for q, bound in sites:
        e=exp_at(q,x)
        for alpha in product(range(bound+1), repeat=d):
            k=sum(alpha)
            if k<=bound:
                out.append(F(mon(x,alpha),2)*(e+(-1)**k/e))
    return out


def incr_rank_select(columns):
    basis={}
    for index,col in enumerate(columns):
        v=list(col)
        for j,u in sorted(basis.items()):
            scalar=v[j]
            if scalar:
                v=[s-scalar*t for s,t in zip(v,u)]
        nz=next((j for j,u in enumerate(v) if u), None)
        if nz is not None:
            basis[nz]=[s/v[nz] for s in v]
        if len(basis)==len(v):
            return len(basis),index+1
    return len(basis),len(columns)


rank_total=used=rows=0
panels=(
 (((2,),2),),
 (((2,),5),((3,),3)),
 (((2,1),4),),
 (((2,1),3),((1,3),4)),
 (((2,3),4),((F(1,3),2),2)),
 (((2,1,1),2),((1,1,3),3)),
)
for sites in panels:
    d=len(sites[0][0])
    def sample(x):
        return next((u for u in x if u),0)>0
    nodes=sorted((x for x in product(range(-20,21) if d==1 else range(-6,7),repeat=d) if sample(x)),
                 key=lambda x:(max(map(abs,x)),sum(map(abs,x)),x))
    cs=[row_values(x,sites) for x in nodes]
    rank,consumed=incr_rank_select(cs)
    assert rank==len(cs[0])
    assert all(row_values(x,sites)==row_values(tuple(-u for u in x),sites)
               for x in nodes[:80])
    rank_total+=rank
    used+=consumed
    rows+=min(len(nodes),80)

dual=0
for n in range(3,85):
    for j in range(1,(n+1)//2):
        p=F(j,n)
        z=((1-p)/p)**2
        h=(p*z)/(1-p+p*z)
        # Exact Bernoulli tilt, third cumulants, and deviation of mean.
        assert h==1-p and h*(1-h)==p*(1-p)
        assert h-p==1-2*p and h*(1-h)*(1-2*h)==-p*(1-p)*(1-2*p)
        dual+=1
print("jet panels / exact ranks / points used / reflected evaluations / Bernoulli tilts:",
      len(panels),rank_total,used,rows,dual)
