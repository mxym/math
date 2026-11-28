#!/usr/bin/env python3
"""Exact finite contextual directions, class spans, and simultaneous-lift failure."""
from fractions import Fraction as Q
from itertools import product, combinations
from collections import Counter, defaultdict
from random import Random
def rref(res,d):
    table={}
    for vv in res:
        v=list(map(Q,vv))
        for j in sorted(table):
            v=[u-v[j]*w for u,w in zip(v,table[j])]
        if any(v):
            j=next(k for k,u in enumerate(v) if u)
            table[j]=[u/v[j] for u in v]
    for j in sorted(table,reverse=True):
        for k in sorted(table):
            if k<j:table[k]=[u-table[k][j]*w for u,w in zip(table[k],table[j])]
    return tuple(tuple(table[k]) for k in sorted(table))
def mat(a,v):return tuple(sum(x*y for x,y in zip(r,v)) for r in a)
def scale(v,s):return tuple(x*s for x in v)
def rsum(vs,d):return tuple(map(sum,zip((0,)*d,*vs)))
def direct(f,x,y,out):
    return rsum((scale(f[i][j],x[i]*y[j]) for i,j in product(range(len(x)),range(len(y)))),out)
def norm(v):
    u=next(z for z in v if z)
    return tuple(Q(z,u) for z in v)
def zero_kernel(rows,U,d):
    R=rref(rows,len(U))
    piv=[next(i for i,v in enumerate(row) if v) for row in R]
    vs=[]
    for j in set(range(len(U)))-set(piv):
        a=[Q(0)]*len(U);a[j]=1
        for i,p in enumerate(piv):a[p]=-R[i][j]
        vs.append(rsum((scale(u,x) for u,x in zip(U,a)),d))
    return rref(vs,d)
def carrier(U,B,ctx,d):
    rows=[]
    for C in ctx:
        for b in B:
            u=C(b)
            for i,j in combinations(range(len(u)),2):
                t=[C(v) for v in U]
                rows.append(tuple(u[i]*v[j]-u[j]*v[i] for v in t))
    return zero_kernel(rows,U,d)
E=((1,0,0),(0,1,0),(0,0,1))
TAB=(((1,0),(0,1),(1,1)),((0,1),(1,1),(1,0)),((1,1),(1,0),(1,0)))
z=(1,2,-2)
for y in E:
    assert norm(direct(TAB,z,y,2))==norm(direct(TAB,E[0],y,2))
    assert norm(direct(TAB,y,z,2))==norm(direct(TAB,y,E[0],2))
assert direct(TAB,z,z,2)==(-3,4)
rng=Random(12469);panels=hist=pieces=merges=0
for p in range(120):
    f=tuple(tuple(tuple(rng.randrange(0,4) for _ in range(3)) for j in range(3)) for i in range(3))
    X=tuple(E)+(E[p%3],(1,1,0));Y=tuple(E)+(E[(p//3)%3],(0,1,1))
    maps=(((1,1,0),(0,1,1)),((1,0,1),(0,0,1)),
          ((1,1,1),(1,0,0)))
    C=tuple(lambda v,A=A:mat(A,v) for A in maps)
    F=lambda x,y:direct(f,x,y,3)
    vals=[F(x,y) for x,y in product(X,Y)]
    if any(not any(c(z)) for c,z in product(C,vals)):continue
    U=rref(vals,3); Ux=rref(X,3);Uy=rref(Y,3)
    CX=tuple(lambda u,y=y,c=c:c(F(u,y)) for y,c in product(Y,C))
    CY=tuple(lambda v,x=x,c=c:c(F(x,v)) for x,c in product(X,C))
    bx=defaultdict(list);by=defaultdict(list)
    for b in X:bx[carrier(Ux,(b,),CX,3)].append(b)
    for b in Y:by[carrier(Uy,(b,),CY,3)].append(b)
    assert len(bx)==len({tuple(norm(c(x)) for c in CX) for x in X})
    assert len(by)==len({tuple(norm(c(y)) for c in CY) for y in Y})
    comb=defaultdict(list); counts=Counter()
    for a,b in product(bx.values(),by.values()):
        W=rref((F(x,y) for x,y in product(rref(a,3),rref(b,3))),3)
        k=carrier(U,W,C,3)
        counts[k]+=len(a)*len(b);comb[k].extend(W);pieces+=1
    want=defaultdict(list)
    for z in vals:want[carrier(U,(z,),C,3)].append(z)
    assert len(want)==len({tuple(norm(c(z)) for c in C) for z in vals})
    assert counts=={k:len(v) for k,v in want.items()}
    for k,v in want.items():assert rref(comb[k],3)==rref(v,3)
    merges+=len(bx)*len(by)-len(want)
    ans=Counter()
    for k,c in counts.items():
        for M in C:
            nz=next(mat_dir for row in comb[k] if any(mat_dir:=M(row)))
            ans[norm(nz)]+=c
    assert ans==Counter(norm(c(z)) for c,z in product(C,vals))
    panels+=1;hist+=len(vals)*len(C)
print(f"PASS: {panels} exact carrier panels, {pieces} class-span pieces, {merges} merged pieces and {hist} complete readings")
