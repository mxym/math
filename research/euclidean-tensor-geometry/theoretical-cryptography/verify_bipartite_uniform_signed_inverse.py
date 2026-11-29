#!/usr/bin/env python3
"""Exact rational graph, cap and Schur checks of bipartite regularization."""
from fractions import Fraction as F
from itertools import combinations,product
from random import Random

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")

def adjacency(n,edges):
    H=[{} for _ in range(n)]
    for i,j,s in edges:
        assert i!=j and s in (-1,1) and j not in H[i]
        H[i][j]=H[j][i]=s
    return H

def matrix(H,z):
    A=[{j:F(-s) for j,s in h.items()} for h in H]
    for i in range(len(H)): A[i][i]=F(z)
    return A

def eliminate(A,order):
    gone=set()
    for k in order:
        d=A[k][k]
        assert d>0 and k not in gone
        near=[j for j in A[k] if j!=k and j not in gone and A[k][j]]
        for i,x in enumerate(near):
            for y in near[i:]:
                v=A[x].get(y,F(0))-A[x][k]*A[k][y]/d
                A[x][y]=A[y][x]=v
        gone.add(k)
        for i in near: A[i].pop(k,None)

def cap():
    E=[]
    for a in (0,5):
        for i in (0,3,4):
            E.extend([(a+i,a+1,+1),(a+i,a+2,+1 if i==0 else -1)])
    return E+[(3,8,1),(4,9,-1)]

C=adjacency(10,cap())
assert [len(x) for x in C]==[2,3,3,3,3,2,3,3,3,3]

def build(H,edges):
    n=len(H)
    m=len(edges)
    E=[]
    for k,(i,j,s) in enumerate(edges):
        r=2*n+2*k
        c=2*n+2*m+10*k
        E.extend([(i,r,1),(r,j,s),(n+i,r+1,1),(r+1,n+j,s)])
        E.extend([(c+a,c+b,t) for a,b,t in cap()])
        E.extend([(r,c,1),(r+1,c+5,1)])
    H2=adjacency(2*n+12*m,E)
    assert len(H2)==20*n
    assert all(len(v)==3 for v in H2)
    color={0:0}
    todo=[0]
    while todo:
        x=todo.pop()
        for y in H2[x]:
            if y not in color: color[y]=1-color[x];todo.append(y)
            assert color[y]!=color[x]
    assert len(color)==len(H2)
    return H2

rng=Random(106887)
models=[(4,list(combinations(range(4),2))),
        (6,list(product(range(3),range(3,6)))),
        (8,[(i,j) for i,j in combinations(range(8),2) if (i^j).bit_count()==1])]
capchecks=0
for z in (F(9,4),F(5,2),F(8,3),F(27,10),F(3)):
    M=matrix(C,z)
    eliminate(M,[j for j in range(10) if j not in (0,5)])
    c=z/(z*z-2)
    assert M[0][0]==M[5][5]==1/c and not M[0].get(5,F(0))
    capchecks+=1

graphs=shifts=cells=0
for n,edge in models:
    for _ in range(3):
        E=[(i,j,rng.choice((-1,1))) for i,j in edge]
        H=adjacency(n,E)
        H2=build(H,E)
        graphs+=1
        for z in (F(53,20),F(27,10),F(3)):
            c=z/(z*z-2)
            d=z-c
            t=z*d-3
            M=matrix(H,t)
            # Some arbitrary signed examples do not satisfy the source SPD
            # promise at the smaller shifts. Verify the Schur identity anyway.
            R=matrix(H2,z)
            eliminate(R,range(2*n,len(R)))
            for i in range(2*n):
                for j in range(2*n):
                    y=M[i%n].get(j%n,F(0))/d if i//n==j//n else F(0)
                    assert R[i].get(j,F(0))==y
                    cells+=1
            if t>3:
                eliminate(M,range(1,n))
                eliminate(R,range(1,2*n))
                assert 1/R[0][0]==d/M[0][0]
            shifts+=1

print("PASS two-port caps, physical cubic bipartite graphs, Schur shifts, entries",
      capchecks,graphs,shifts,cells)
