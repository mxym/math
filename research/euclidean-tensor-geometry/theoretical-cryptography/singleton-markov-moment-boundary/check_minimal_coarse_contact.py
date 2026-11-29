#!/usr/bin/env python3
"""Exact generating polynomials for the minimal maximal-contact examples."""
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, eye, ones, zeros, Rational


def pgfs(P,L,nmax):
    d=len(L)
    m=[[F(1)] for _ in range(d)]
    out=[]
    for k in range(1,nmax+1):
        nex=[[F(0)]*(k+1) for i in range(d)]
        for i,j in product(range(d),repeat=2):
            for a,x in enumerate(m[j]):
                nex[i][a+L[i]]+=P[i][j]*x
        m=nex
        out.append(m)
    return out


a=[1,-1,1,-1]
b=[0,-1,0,1]
P=tuple(tuple(F(1,4)+F(x*y,16) for y in b) for x in a)
dv=[F(x,64) for x in (-4,3,-4,5)]

def lift(g):
    t=[i for i,q in enumerate(g) for _ in range(q)]
    pp=[[P[i][j]/g[j] for j in t] for i in t]
    aa=[dv[i]/g[i] for i in t]
    assert all(min(x)>0 and sum(x)==1 for x in pp)
    return pp,[int(i>=2) for i in t],aa


from math import comb
checks=cells=0
for g in [(1,1,1,1),(2,1,1,1),(1,3,2,1),(4,1,2,2),(1,1,2,3)]:
    S,L,h=lift(g)
    for n,m in enumerate(pgfs(S,L,18),1):
        ff=[sum(h[i]*m[i][j] for i in range(len(L))) for j in range(n+1)]
        cc=F(1,64)*F(-1,16)**(n-1)
        assert ff==[(-1)**(n-j)*comb(n,j)*cc for j in range(n+1)]
        assert sum(map(abs,ff))/2 == F(1,64)*F(1,8)**(n-1)
        checks+=1
        cells+=n+1
print("Exact positive clones / maximal-contact horizons / coefficient cells:",5,checks,cells)


def mat_from(rows):
    return Matrix([[Rational(x,sum(a)) for x in a] for a in rows])


Ps=[mat_from([[1,2,3],[2,2,5],[3,1,2]]),
    mat_from([[4,1,3,1],[1,5,2,2],[3,4,1,2],[2,1,2,4]]),
    mat_from([[2,1,2,3],[2,1,2,3],[2,1,2,3],[2,1,2,3]])]
short=seq=long=0
for P in Ps:
    d=P.rows
    L=[1]+[0]*(d-1)
    pi=next(iter((P.T-eye(d)).nullspace()))
    pi=pi/sum(pi)
    w=eye(d)[:,0]-pi[0]*ones(d,1)
    s=Matrix.hstack(*(P**j*w for j in range(d))).rank()
    fs=[[P[i,j] for j in range(d)] for i in range(d)]
    pv=pgfs(fs,L,40)
    for n,rows in enumerate(pv,1):
        A=Matrix(rows)
        R=A[1:,:]-ones(d-1,1)*A[:1,:]
        assert R.rank()==min(n,s)
        short+=1
        if n>=32:
            M=Matrix([[sum(comb(j,k)*R[i,j] for j in range(k,n+1))
                       for k in range(1,s+1)] for i in range(d-1)])
            assert M.rank()==s
            long+=1
    alpha=Matrix([[1,-1]+[0]*(d-2)])
    aa=[(alpha*P**j*eye(d)[:,0])[0] for j in range(13)]
    b=[0]+[(P**j)[0,0] for j in range(1,13)]
    convol=[1]+[0]*12
    for k in range(1,6):
        for n in range(1,13):
            mom=sum(comb(j,k)*(pv[n-1][0][j]-pv[n-1][1][j]) for j in range(k,n+1))
            got=sum(convol[t]*sum(aa[:n-t]) for t in range(n))
            assert got==mom
            seq+=1
        convol=[sum(convol[j]*b[i-j] for j in range(i+1)) for i in range(13)]
print("Full single-site ranks / large-window first-rank moment checks / renewal identities:",short,long,seq)
