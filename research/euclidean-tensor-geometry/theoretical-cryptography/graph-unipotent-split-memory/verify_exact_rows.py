#!/usr/bin/env python3
"""Literal paths versus propagated row spaces, period lengths and exact plateaus."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def mm(A, B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)


def identity(d):
    return tuple(tuple(int(i == j) for j in range(d)) for i in range(d))


def inverse(A):
    d = len(A)
    X = [list(map(F,a+b)) for a,b in zip(A,identity(d))]
    for j in range(d):
        i = next(i for i in range(j,d) if X[i][j])
        X[j],X[i] = X[i],X[j]
        w = X[j][j]
        X[j] = [x/w for x in X[j]]
        for i in range(d):
            if i != j:
                c = X[i][j]
                X[i] = [a-c*b for a,b in zip(X[i],X[j])]
    return tuple(tuple(row[d:]) for row in X)


def basis(rows, d):
    pivots = {}
    for row in rows:
        row = list(map(F,row))
        for j,b in sorted(pivots.items()):
            c=row[j]
            row=[u-c*v for u,v in zip(row,b)]
        for j in range(d):
            if row[j]:
                c=row[j]
                pivots[j]=tuple(u/c for u in row)
                break
    for j, row in sorted(pivots.items(), reverse=True):
        for k in tuple(i for i in pivots if i < j):
            c=pivots[k][j]
            pivots[k]=tuple(a-c*b for a,b in zip(pivots[k],row))
    return tuple(pivots[j] for j in sorted(pivots))


def table(edges, n, f, row, d, horizon):
    history=[tuple(basis((row,),d) if u==f else () for u in range(n))]
    for _ in range(horizon):
        hist=history[-1]
        history.append(tuple(basis((z for a,b,A in edges if a==u for z in mm(hist[b],A)),d)
                             for u in range(n)))
    return history


def literal(edges,n,u,k,d):
    if k==0:
        return [(u,identity(d))]
    return [(v,mm(B,A)) for a,b,A in edges if a==u for v,B in literal(edges,n,b,k-1,d)]


def fixed_loops(edges, n, ell, d):
    # DP witness by exact length rather than simple-cycle enumeration.
    out=[]
    for u in range(n):
        paths={u:identity(d)}
        for _ in range(ell):
            paths={b:mm(A,paths[a]) for a,b,A in edges if a in paths}
        out.append(paths[u])
    return out


def poly_plateau_check(edges,n,f,ell,row,grades):
    d=len(row)
    lim=ell*(d*n+12)-1
    hist=table(edges,n,f,row,d,lim)
    B=fixed_loops(edges,n,ell,d)
    Bi=[inverse(A) for A in B]
    compare=plateaus=equal_cut=0
    profiles=set()
    for h in range(5):
        for u in range(n):
            expected=basis((z for v,M in literal(edges,n,u,h,d) if v==f for z in mm((row,),M)),d)
            assert expected==hist[h][u]
            compare+=1
    for a in range(ell):
        last=None
        stable=0
        powI=[identity(d)]*n
        for k in range(lim//ell+1):
            V=tuple(basis(mm(rows,Pi),d) for rows,Pi in zip(hist[a+k*ell],powI))
            if last:
                assert all(len(basis(X+Y,d))==len(Y) for X,Y in zip(last,V))
                if V==last:
                    stable+=1
                else:
                    assert stable<d
                    stable=0
            if stable==d:
                plateaus+=1
            last=V
            powI=[mm(H,Pi) for H,Pi in zip(powI,Bi)]
            if k>=d*n+2:
                # Every fixed graph macro-loop yields the whole later row space.
                for u in range(n):
                    assert basis(mm(hist[a+k*ell][u],B[u]),d)==hist[a+(k+1)*ell][u] if a+(k+1)*ell<=lim else True
                    equal_cut+=1
        assert stable>=d
        for V in last:
            if V:
                profiles.add(tuple(len(basis((r[j:] for r in V),d-j)) for j in grades))
    assert len(profiles)==1
    return compare,plateaus,equal_cut,next(iter(profiles))


def strongly_connected(edges,n):
    for u in range(n):
        seen={u}
        for _ in range(n):
            seen|={v for x,v in edges if x in seen}
        if len(seen)<n:
            return False
    return True


def period_conductor_checks():
    good=checked=0
    # Exhaust every 3-vertex simple directed graph, including self-loops.
    pairs=list(product(range(3),repeat=2))
    for m in range(1<<len(pairs)):
        E=[e for j,e in enumerate(pairs) if m>>j&1]
        if not strongly_connected(E,3):
            continue
        dist=[0,None,None]
        for _ in range(3):
            for u,v in E:
                if dist[u] is not None and dist[v] is None:
                    dist[v]=dist[u]+1
        g=0
        for u,v in E:
            g=gcd(g,dist[u]+1-dist[v])
        assert g>0
        for u in range(3):
            current={u}
            for k in range(43):
                if k>=34:
                    expect={v for v in range(3) if (k-dist[v]+dist[u])%g==0}
                    assert expect==current
                    checked+=1
                current={v for i,v in E if i in current}
        good+=1
    return good,checked


I=identity(3)
A=((1,1,0),(0,1,0),(0,0,1))
B=((1,0,0),(0,1,1),(0,0,1))
graph1=[(0,1,I),(0,2,I),(1,0,A),(2,0,B),(1,2,I),(2,1,I)]
graph2=[(0,1,I),(0,2,I),(1,0,A),(2,0,B)]
graph3=[(0,0,A),(0,0,B)]
print("period/conductor graph cases:",*period_conductor_checks())
print("paths/plateaus/fixed cuts/grade profiles:",
      poly_plateau_check(graph1,3,0,3,(1,0,0),(0,1,2)),
      poly_plateau_check(graph2,3,0,4,(0,1,0),(0,1,2)),
      poly_plateau_check(graph3,1,0,1,(1,0,0),(0,1,2)))

# Raw gauge fixture: two of the outgoing edge matrices are not unipotent,
# but their canonical two-edge return products have the desired filtration.
P=[I,((-1,0,0),(0,1,0),(0,0,1)),((0,1,0),(1,0,0),(0,0,1))]
Pi=list(map(inverse,P))
raw=[(u,v,mm(mm(P[v],M),Pi[u])) for u,v,M in graph2]
assert raw[0][2][0][0]==-1 and raw[1][2][0][1]==1
pairs=0
for u in range(3):
    for k in range(7):
        for (v,X),(w,Y) in zip(literal(raw,3,u,k,3),literal(graph2,3,u,k,3)):
            assert v==w and mm(mm(Pi[v],X),P[u])==Y
            pairs+=1
print("literal raw-gauge telescoping replays:",pairs)
