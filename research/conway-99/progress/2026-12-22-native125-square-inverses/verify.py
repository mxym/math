#!/usr/bin/env python3
"""Exact blind-edge and one-anchor bounds for a physical matched square."""
from fractions import Fraction as Q
from itertools import product
def solve(M,b):
    R=[list(map(Q,a))+[Q(d)] for a,d in zip(M,b)]
    for i in range(len(b)):
        h=next(h for h in range(i,len(b)) if R[h][i])
        R[i],R[h]=R[h],R[i]
        d=R[i][i]; R[i]=[x/d for x in R[i]]
        for h in range(len(b)):
            if i!=h:
                d=R[h][i];R[h]=[x-d*y for x,y in zip(R[h],R[i])]
    return [r[-1] for r in R]
def quad(M,v):
    return sum(x*y for x,y in zip(v,solve(M,v)))
def G(i,j,p,q,signs):
    n=len(signs)
    A=[[0]*n for _ in range(n)]
    for k,(x,y) in enumerate([(0,1),(2,3),(0,2),(1,3)]):
        for s,t in [(x,y),(x,4+k),(y,4+k)]:A[s][t]=A[t][s]=1
    A[4][5]=A[5][4]=i;A[6][7]=A[7][6]=j
    if p==1:
        M=[[3*(u==v)-A[u][v]+Q(1,9) for v in range(n)] for u in range(n)]
        return Q(1,9)-Q(1,81)*quad(M,[1]*n)
    M=[[7*(3*(u==v)-A[u][v])+2 for v in range(n)]+[-11] for u in range(n)]
    M.append([-11]*n+[99]);z=[7*x+2 for x in signs]+[-11]
    return 25-quad(M,z)
base=[1,1,-1,-1,-1,1,0,0]
r8=[Q(292,23),Q(233,19),Q(1184,95),Q(59,5)]
r9=[Q(179,17),Q(568,55),Q(579,55),Q(51,5)]
for a,b in product(range(2),repeat=2):
    c=a+b;ix=2*a+b
    g=-G(a,b,1,0,[0]*8)
    assert g==[Q(1,23),Q(2,19),Q(1,5)][c]
    assert max((3*n-g*n*n)//2 for n in range(20-3*c))==[20,10,5][c]
    for S,E,L in [(base,r8,[10,8,9,6]),(base+[1],r9,[4,3,4,3])]:
        r=G(a,b,0,0,S);assert r==E[ix] and 28//(28-2*r)==L[ix]
print("PASS: 4 physical cap graphs; all exact Schur, blind-edge and fixed-residue bounds.")
