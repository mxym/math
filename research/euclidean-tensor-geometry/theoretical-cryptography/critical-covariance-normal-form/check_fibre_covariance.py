#!/usr/bin/env python3
"""Independent fibre-table checks for a rank-two nonprincipal covariance atom."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

pdim = 4
V = tuple(range(pdim))
lower = (set(), set(), {0,1}, {0,1})
covers = [(i,j) for j in V for i in lower[j]]
powerset = [frozenset(i for i in V if bit>>i&1) for bit in range(1<<pdim)]
ideals = [i for i in powerset if all(lower[j] <= i for j in i)]
uppers = [frozenset(V)-i for i in ideals]
def zero():
    return [[F(0) for _ in V] for _ in V]
def gram(rows, random_values):
    return [[sum(w*y[i]*y[j] for (w,_,_),y in zip(rows, random_values))
             for j in V] for i in V]
def cond(rows, upper, values):
    m = defaultdict(lambda: [F(0)]*5)
    keys = [(tag,tuple(x[j] for j in sorted(upper))) for _,tag,x in rows]
    for (w,_,_),key,z in zip(rows,keys,values):
        m[key][0] += w
        for j in V:
            m[key][j+1] += w*z[j]
    return [tuple(m[key][j+1]/m[key][0] for j in V) for key in keys]
def sub(x,y):
    return [tuple(a-b for a,b in zip(u,v)) for u,v in zip(x,y)]
def mv(g,x):
    return tuple(sum(y*z for y,z in zip(r,x)) for r in g)
def mm(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def tr(a):
    return list(zip(*a))

k,l,c = 45,28,53
nu = F(1+c*c,2)
summands = [
    (frozenset({2,3}), F(1,3), (2,4,0,0)),
    (frozenset({2,3}), F(2,5), (6,-2,0,0)),
    (frozenset({2}), F(1,7), (4,2,0,0)),
    (frozenset({3}), F(3,5), (2,0,0,0)),
]
expect = defaultdict(zero)
tags = [(F(1,2), "sentinel", ())]
tags += [(F(1,50), "cover", edge) for edge in covers]
for K,b,v in summands:
    for i in V:
        for j in V:
            expect[K][i][j] += b*v[i]*v[j]
    for sign in (-1,1):
        tags.append((b/512,"atom",(K,tuple(sign*16*x for x in v))))
tags.append((1-sum(a for a,_,_ in tags),"default",()))
rows = []
for tag,(mass,kind,data) in enumerate(tags):
    assert mass > 0
    for a in product((-1,1),repeat=pdim):
        if kind == "sentinel":
            x = list(a)
        else:
            x = [c*b for b in a]
            if kind == "cover":
                i,j = data
                x[i] = (k+l*a[j])*a[i]
            if kind == "atom":
                K,v = data
                chi = 1
                for i in K:
                    chi *= a[i]
                x = [b+chi*s for b,s in zip(x,v)]
        assert all(b%2 for b in x)
        rows.append((mass/16,tag,tuple(x)))
assert len({(a,b) for _,a,b in rows}) == len(rows)

shear = [[1,0,3,-2],[0,1,2,1],[0,0,1,0],[0,0,0,1]]
inv = [[1,0,-3,2],[0,1,-2,-1],[0,0,1,0],[0,0,0,1]]
for flag in (0,1):
    r = rows if not flag else [(w,t,mv(shear,x)) for w,t,x in rows]
    Y = [x for _,_,x in r]
    Z = [[F(0)]*4 for _ in r]
    for j in V:
        ancestor = frozenset(i for i in V if j in lower[i])
        avg = cond(r,ancestor,Y)
        for z,y,m in zip(Z,Y,avg):
            z[j] = y[j]-m[j]
    assert gram(r,Z) == [[nu if i==j else 0 for j in V] for i in V]
    U = [mv(inv,y) for y in Y] if flag else Y
    R = sub(U,Z)
    for i in V:
        for j in V:
            g = sum(w*y[i]*z[j] for (w,_,_),y,z in zip(r,Y,Z))
            assert g/nu == (shear[i][j] if flag else (i==j))
    pieces = {}
    for K in sorted(uppers,key=len):
        P = cond(r,K,R)
        for KK,Q in pieces.items():
            if KK < K:
                P = sub(P,Q)
        pieces[K] = P
        assert gram(r,P) == expect.get(K,zero())
    for I in ideals:
        A = frozenset(V)-I
        R0 = gram(r,sub(Y,cond(r,A,Y)))
        observed = mm(mm(inv,R0),tr(inv)) if flag else R0
        predicted = [[nu if i==j and i in I else 0 for j in V] for i in V]
        for K,m in expect.items():
            if K&I:
                predicted = [[predicted[i][j]+m[i][j] for j in V] for i in V]
        assert observed == predicted, (flag,I)
print("letters / atoms / two-chart ideal panels:",len(rows),len(expect),2*len(ideals))
