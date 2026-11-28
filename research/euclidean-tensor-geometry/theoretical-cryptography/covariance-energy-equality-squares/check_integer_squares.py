#!/usr/bin/env python3
"""Exact intrinsic-energy checks of the two integer examples."""
from fractions import Fraction as F
from itertools import product


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def mul(a,b):
    return [[dot(x,y) for y in zip(*b)] for x in a]


def inverse(a):
    d=len(a)
    cols=[list(row)+[F(i==j) for j in range(d)] for i,row in enumerate(a)]
    for j in range(d):
        k=next(i for i in range(j,d) if cols[i][j])
        cols[k],cols[j]=cols[j],cols[k]
        s=cols[j][j]
        cols[j]=[x/s for x in cols[j]]
        for i in range(d):
            if i!=j:
                s=cols[i][j]
                cols[i]=[x-s*y for x,y in zip(cols[i],cols[j])]
    return [r[d:] for r in cols]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def energy(points, keep):
    groups={}
    d=len(keep)
    for v in points:
        g=tuple(v[j] for j in range(len(v)) if j not in keep)
        groups.setdefault(g,[]).append([F(v[j]) for j in keep])
    covs=[]
    for cell in groups.values():
        mu=[sum(x)/len(cell) for x in zip(*cell)]
        covs.append((F(len(cell),len(points)),[
            [sum((u[i]-mu[i])*(u[j]-mu[j]) for u in cell)/len(cell)
             for j in range(d)] for i in range(d)]))
    m=[[sum(w*q[i][j] for w,q in covs) for j in range(d)] for i in range(d)]
    mi=inverse(m)
    return sum(w*trace(mul(mul(mi,q),mul(mi,q))) for w,q in covs),m


FZ,V,W,J=(0,),(0,1),(0,2),(0,1,2)
first=[(s*(3 if (a,b)==(1,1) else 1),a,b)
       for a,b,s in product((0,1),(0,1),(-1,1))]
second=[(((1 if (a if c==0 else b) else -2)+s),a,b,c)
        for a,b,c,s in product((-1,0,1),(-1,0,1),(0,1),(-1,1))]
q1,q2=([energy(pts,axes)[0] for axes in (FZ,V,W,J)] for pts in (first,second))
assert q1==[F(7,3),F(22,9),F(22,9),F(3)]
assert q2==[F(1),F(9,4),F(9,4),F(3)]
delta=lambda q:q[1]+q[2]-q[0]-q[3]
assert delta(q1)==F(-4,9)
assert delta(q2)==F(1,2)
assert energy(first,FZ)[1]==[[3]]
assert all(x[0]%2 for x in first)
assert (1,0,0) in first and (-1,0,0) in first
print("integer letters / covariance energies / signed defects:", len(first), len(second), 8, delta(q1), delta(q2))
