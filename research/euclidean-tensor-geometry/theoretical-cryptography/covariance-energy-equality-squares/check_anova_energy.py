#!/usr/bin/env python3
"""Exact energy cancellation and nonnegative ANOVA losses."""
from fractions import Fraction as F
from itertools import product
from random import Random


rng=Random(1230)
axes=3
Id=[F(1)]*axes
al=[F(1,2),F(1),F(1)]
bl=[F(1),F(2,3),F(1)]
p=(F(1,3),F(2,3))
pa=((F(1,5),F(4,5)),(F(2,3),F(1,3)))
pb=((F(3,5),F(2,5)),(F(1,4),F(3,4)))
cells=list(product(range(2), repeat=3))


def sca(x,k):
    return [[v*k for v in row] for row in x]


def add(x,y):
    return [[v+w for v,w in zip(r,s)] for r,s in zip(x,y)]


def inner(x,y):
    return sum(v*w for r,s in zip(x,y) for v,w in zip(r,s))


def norm(x):
    return inner(x,x)


def con(x,l):
    return [[x[i][j]*l[i]*l[j] for j in range(axes)] for i in range(axes)]


def outer(a):
    return [[x*y for y in a] for x in a]


def mat_sum(vals):
    t=[[F(0) for j in range(axes)] for i in range(axes)]
    for x in vals:
        t=add(t,x)
    return t


strict=both=0
for k in range(240):
    T={(c,a,b):add(outer([F(rng.randrange(-4,5),7) for _ in Id]),outer(Id))
       for c,a,b in cells}
    A={c:outer([F(rng.randrange(1,7),5),0,0]) for c in range(2)}
    B={c:outer([0,F(rng.randrange(1,7),5),0]) for c in range(2)}
    C0={c:mat_sum(sca(T[c,a,b],pa[c][a]*pb[c][b])
                   for a,b in product(range(2),repeat=2)) for c in range(2)}
    Cx={(c,a):mat_sum(sca(T[c,a,b],pb[c][b]) for b in range(2))
        for c,a in product(range(2),repeat=2)}
    Cy={(c,b):mat_sum(sca(T[c,a,b],pa[c][a]) for a in range(2))
        for c,b in product(range(2),repeat=2)}
    energies=[F(0)]*4
    losses=[F(0)]*4
    for c,a,b in cells:
        w=p[c]*pa[c][a]*pb[c][b]
        Fa=add(Cx[c,a],sca(C0[c],-1))
        Fb=add(Cy[c,b],sca(C0[c],-1))
        Fab=mat_sum([T[c,a,b],sca(Cx[c,a],-1),sca(Cy[c,b],-1),C0[c]])
        eta0=norm(C0[c])-norm(con(C0[c],al))-norm(con(C0[c],bl))+norm(con(con(C0[c],al),bl))
        values=(norm(Fab),norm(Fa)-norm(con(Fa,bl)),norm(Fb)-norm(con(Fb,al)),eta0)
        assert all(v>=0 for v in values)
        for i,v in enumerate(values):
            losses[i]+=w*v
        both+=int(eta0>0)
        vals=(T[c,a,b],add(con(Cy[c,b],al),A[c]),add(con(Cx[c,a],bl),B[c]),
              mat_sum([con(con(C0[c],al),bl),A[c],B[c]]))
        for i,M in enumerate(vals):
            energies[i]+=w*norm(M)
    assert energies[0]+energies[3]-energies[1]-energies[2]==sum(losses)
    strict+=int(sum(losses)>0)
print("energies / strict square deficits / nonzero cross-block losses:", 240, strict, both)
