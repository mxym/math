#!/usr/bin/env python3
"""Direct finite covariance charts and rank-one moment phase checks."""
from fractions import Fraction as F

def matcov(raw):
    mass=sum(p for x,p in raw)
    n=len(raw[0][0])
    m=[sum(p*x[j] for x,p in raw)/mass for j in range(n)]
    C=[[sum(p*(x[i]-m[i])*(x[j]-m[j]) for x,p in raw)
        for j in range(n)] for i in range(n)]
    return mass,C
def covs(g,t):
    z=sum(a*t**w for E in g for x,w,a in E)
    return [matcov([(x,a*t**w/z) for x,w,a in E]) for E in g]
def det(M):
    return M[0][0]*M[1][1]-M[0][1]*M[1][0]
def e1e2(g,c,t):
    mats=[K for p,K in covs(g,t)]
    G=[[sum(M[i][j] for M in mats) for j in range(2)] for i in range(2)]
    C=mats[c]
    u=(G[1][1]*C[0][0]+G[0][0]*C[1][1]-2*G[0][1]*C[1][0])/det(G)
    v=det(C)/det(G)
    return u,v
def transform(g):
    return [[((2*x[0]+x[1],x[0]+x[1]),w,a) for x,w,a in C] for C in g]
def at(x,e1,e2):
    return x*x-e1*x+e2

covariances=phases=0
for swap in (0,1):
    g=[
      [((0,0),0,1),((1,0),0,1)],
      [((0,0),0,1),((0,1),1,2)],
      [((0,0),2,1),((1,0),3 if swap else 2,1),
                         ((0,1),2 if swap else 3,1)],
    ]
    ex1=F(1,4) if swap else F(3,2)
    ex2=F(1,2)
    if not swap:
        assert at(F(1),ex1,ex2)==at(F(1,2),ex1,ex2)==0
    for k in range(9,29):
        t=F(1,2**k)
        e1,e2=e1e2(g,2,t)
        assert e1e2(transform(g),2,t)==(e1,e2)
        assert abs(e1/t**(1 if swap else 2)-ex1)<72*t
        assert abs(e2/t**4-ex2)<72*t
        covariances+=1

g=[
    [((0,),0,1)],
    [((0,),1,1),((1,),3,1)],
    [((0,),3,1),((1,),4,1)],
]
for k in range(9,29):
    t=F(1,2**k)
    mats=covs(g,t)
    G=sum(M[0][0] for p,M in mats)
    for s,alpha,b in ((1,0,1),(2,1,2),(3,3,1),(4,5,1)):
        energy=sum(p*(M[0][0]/(p*G))**s for p,M in mats)
        assert abs(t**alpha*energy-b)<180*t
        if s==1:assert energy==1
        phases+=1
print("direct covariance / chart invariance panels / moment phase samples:",
      covariances,covariances,phases)
