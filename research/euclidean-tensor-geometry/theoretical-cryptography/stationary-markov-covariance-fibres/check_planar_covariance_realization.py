#!/usr/bin/env python3
"""Independent integer arithmetic checks of the occupation covariance lift."""
from itertools import product
from math import lcm
from random import Random


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def outer(x,y):
    return tuple(tuple(a*b for b in y) for a in x)


def add(X,Y):
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(X,Y))


def tr(X):
    return tuple(zip(*X))


def mul(X,Y):
    Z=tr(Y)
    return tuple(tuple(dot(a,b) for b in Z) for a in X)


def scale(n,X):
    return tuple(tuple(n*a for a in r) for r in X)


def sm(X):
    return add(X,tr(X))


def complete(rows, epsinv):
    """Column vectors scaled by epsinv, with an integer stationary vector."""
    m=len(rows[0])
    a=[list(x) for x in rows]
    for i in range(m):
        for j in range(i+1,m):
            r=[0]*m
            r[i]=1
            r[j]=-sum(s[i]*s[j] for s in rows)
            a.append(r)
    k=len(rows)
    a=[[epsinv*b for b in r] for r in a]
    for i in range(m):
        r=[0]*m
        r[i]=epsinv
        a.append(r)
        r=[0]*m
        r[i]=-sum(s[i] for s in a[k:])-sum(s[i]//epsinv for s in a[:k])
        a.append(r)
    F=tuple(zip(*a))
    w=(1,)*k+(epsinv,)*(len(a)-k)
    assert all(dot(v,w)==0 for v in F)
    assert all(dot(v,u)==0 for i,v in enumerate(F) for u in F[:i])
    assert all(dot(v,v)>0 for v in F)
    return F,w


def build(m, clauses):
    t=len(clauses)
    table=[]
    for c in clauses:
        row=[0]*m
        for z in c:
            row[abs(z)-1] += 1 if z>0 else -1
        row[-1]+=1
        table.append(row)
    # The exact numerical scale here is sufficient for these fixtures.
    B=40*(m+t+1)**3
    e=100*B*B
    us,wU=complete([[1]*m],e)
    vs,wV=complete(table,e)
    w=wU+wV
    uu=[u+(0,)*len(wV) for u in us]
    vv=[(0,)*len(wU)+v for v in vs]
    denW=dot(w,w)
    rs=[dot(u,u)*dot(v,v) for u,v in zip(uu,vv)]
    ks=[]
    for R in rs:
        ks.append(next(k*R for k in range(1,m+1) if k*R not in ks))
    lim=m*max(rs)
    # Here S, A, and T have a shared denominator D. s and Z are integer matrices.
    d=len(w)
    D=lcm(denW*100*lim*e*e,3*e*e*denW)
    s=scale(D//denW,outer(w,w))
    for u,v,K,R in zip(uu,vv,ks,rs):
        coefficient=(D//(denW*100*lim*e*e))*(K//R)
        s=add(s,scale(coefficient,add(scale(dot(v,v),outer(u,u)),scale(dot(u,u),outer(v,v)))))
    coefficient=D//(3*e*e*denW)
    modes=[scale(coefficient,add(outer(u,v),scale(-1,outer(v,u)))) for u,v in zip(uu,vv)]
    assert len(set(ks))==m
    assert all(dot(r,w)==D*w[i] for i,r in enumerate(s))
    assert all(z>0 for row in s for z in row)
    assert all(mul(s,Z)==mul(Z,s) for Z in modes)
    return s,modes,D,w,len(wU)


rng=Random(812)
panels=[(2,[(1,1,1)]),(2,[(1,1,1),(-1,-1,-1)]),
        (4,[(1,2,3),(-1,-2,-3)]),(5,[(1,2,3),(1,2,4),(-1,-2,-4)])]
for _ in range(12):
    m=rng.randint(2,4)
    panels.append((m,[tuple(rng.choice((-1,1))*rng.randrange(1,m) for _ in range(3))
                      for _ in range(rng.randint(1,5))]))
cases=pairs=canon=lag_checks=0
for m,C in panels:
    S,Z,D,w,off=build(m,C)
    d=len(w)
    A=tuple(tuple(0 for _ in range(d)) for _ in range(d))
    for z in Z:
        A=add(A,z)
    Q=add(S,A)
    Q2=mul(Q,Q)
    base=[sm(Q),sm(Q2),sm(mul(Q2,Q))]
    assert all(not any(v for row in mul(Z[i],Z[j]) for v in row)
               for i in range(m) for j in range(i))
    n=ncanon=0
    for signs in product((-1,1),repeat=m):
        mode=tuple(tuple(0 for _ in range(d)) for _ in range(d))
        for z,s in zip(Z,signs):
            mode=add(mode,scale(s,z))
        Q=add(S,mode)
        assert all(dot(row,w)==D*w[i] for i,row in enumerate(Q))
        real=tuple(j for j in range(len(C)) if abs(sum(signs[abs(l)-1]*(1 if l>0 else -1) for l in C[j])+signs[-1])==4)
        failed=tuple((i,j) for i in range(d) for j in range(i+1,d) if min(Q[i][j],Q[j][i])<=0)
        assert failed==tuple((0,off+j) for j in real)
        assert all(Q[i][i]>0 for i in range(d))
        pairs+=d*(d+1)//2
        good=not failed
        n+=good
        ncanon+=good and signs[-1]==-1
        if signs[0]==1 and m<=4:
            q=mul(Q,Q)
            assert [sm(Q),sm(q),sm(mul(q,Q))]==base
            lag_checks+=3
        cases+=1
    count=sum(all(any(s[abs(l)-1]*(1 if l>0 else -1)==1 for l in c) for c in C)
              for s in product((-1,1),repeat=m-1))
    assert ncanon==count and n==2*count
    canon+=count
print("Formula panels / sign lifts / entry tests / exact lag identities / canonical lifts:",
      len(panels),cases,pairs,lag_checks,canon)
