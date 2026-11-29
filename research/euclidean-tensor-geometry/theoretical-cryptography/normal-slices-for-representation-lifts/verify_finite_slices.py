#!/usr/bin/env python3
"""Finite normal slices, intertwiner counts, and a late flag obstruction."""
from itertools import product
from math import prod

def tables(q,L,form):
    Q=q**L
    if form=="Z":
        return [[(a+b)%Q for b in range(Q)] for a in range(Q)],[[a*b%Q for b in range(Q)] for a in range(Q)]
    ds=[[a//q**i%q for i in range(L)] for a in range(Q)]
    def mul(x,y):
        t=[0]*L
        for i in range(L):
            for j in range(L-i):t[i+j]=(t[i+j]+ds[x][i]*ds[y][j])%q
        return sum(t[i]*q**i for i in range(L))
    return [[sum((ds[a][i]+ds[b][i])%q*q**i for i in range(L)) for b in range(Q)] for a in range(Q)],[[mul(a,b) for b in range(Q)] for a in range(Q)]

def make_ops(q,L,form):
    A,M=tables(q,L,form); Q=q**L
    def dot(a,b):
        t=0
        for u,v in zip(a,b):t=A[t][M[u][v]]
        return t
    def mm(U,V):return tuple(tuple(dot(u,v) for v in zip(*V)) for u in U)
    return Q,A,M,dot,mm

def enum_square(q,L,form,n,base,c=0):
    Q,A,M,dot,mm=make_ops(q,L,form)
    vals=[tuple(range(x,Q,q)) for x in base]
    tgt=tuple(tuple(c if i==j else 0 for j in range(n)) for i in range(n))
    return [X for z in product(*vals) if mm((X:=tuple(tuple(z[i*n:(i+1)*n]) for i in range(n))),X)==tgt]

def test_split():
    old=[]
    for q,L,form in ((2,1,"Z"),(2,2,"Z"),(2,3,"Z"),(2,2,"T"),(2,3,"T"),(3,2,"Z"),(3,2,"T")):
        Q,A,M,dot,mm=make_ops(q,L,form)
        xs=enum_square(q,L,form,3,(0,1,0,0,0,0,0,0,0))
        ps=enum_square(q,L,form,2,(0,1,0,0))
        ss=[x for x in range(0,Q,q) if M[x][x]==0]
        m=Q//q
        assert len(xs)==m*m*len(ps)*len(ss)
        assert sum(X[2][0]==X[2][1]==0 for X in xs)*m==len(xs)
        assert sum(X[0][2]==X[1][2]==0 for X in xs)*m==len(xs)
        assert sum(all(a==0 for a in (X[2][0],X[2][1],X[0][2],X[1][2])) for X in xs)==len(ps)*len(ss)
        graphs=tuple(product(range(0,Q,q),repeat=2))
        for X in xs:
            plane=line=0
            for l in graphs:
                expr=tuple(A[X[2][j]][M[X[2][2]][l[j]]] for j in (0,1))
                test=tuple(dot(l,[A[X[i][j]][M[X[i][2]][l[j]]] for i in (0,1)]) for j in (0,1))
                plane+=int(expr==test)
                z=A[dot(X[2][:2],l)][X[2][2]]
                expr=tuple(A[dot(X[i][:2],l)][X[i][2]] for i in (0,1))
                line+=int(expr==tuple(M[x][z] for x in l))
            assert plane==line==m
        traces=set()
        for X in xs:
            tr=A[A[X[0][0]][X[1][1]]][X[2][2]]
            traces.add(tr)
        assert traces==set(ss)
        old.append((q,L,form,len(xs),m,tuple(ss)))
    print("Split regular-plus-scalar exact framed / invariant flag panels:",old)
    return len(old),sum(z[3] for z in old)

def test_aut():
    q,L,form=2,2,"Z";Q,A,M,dot,mm=make_ops(q,L,form)
    count=0
    for d in (0,2):
        X=((0,1,0),(0,0,0),(0,0,d))
        usable=0
        for s in product(range(Q),repeat=9):
            U=tuple(s[j:j+3] for j in (0,3,6))
            if mm(U,X)!=mm(X,U):continue
            a,b,c,e,f,g,h,j,k=s
            det=(a*(f*k-g*j)-b*(e*k-g*h)+c*(e*j-f*h))%2
            usable+=det
        expected=Q**3*(Q-Q//q)*(Q-Q//q)
        assert usable==expected
        count+=usable
    print("Unmarked automorphisms over Z/4 across both classes:",count)

def delayed():
    panels=0
    for q,m,form in ((2,1,"Z"),(2,3,"Z"),(2,3,"T"),(3,1,"Z"),(3,3,"T")):
        for L in range(1,m+2):
            Q,A,M,dot,mm=make_ops(q,L,form)
            xs=enum_square(q,L,form,2,(0,1,0,0),q**m%Q)
            assert xs
            if q==3 and L>=4:
                xs=[((0,1),(q**m,0))]
            for X in xs:
                has=any(A[X[1][0]][M[X[1][1]][z]]==M[z][A[X[0][0]][M[X[0][1]][z]]] for z in range(0,Q,q))
                assert has==(L<=m)
            panels+=1
    print("Odd delayed depth / raw verification panels:",panels)

if __name__=="__main__":
    print("Mixed/equal shape totals:",*test_split())
    test_aut()
    delayed()
