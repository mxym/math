#!/usr/bin/env python3
"""Bounded synthetic checks for curvature and theta identities."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, exp, pi, sqrt
from random import Random

def curvature_term(r,x):
    return -2*r*((1+r*r)*x+2*r)/(1+2*r*x+r*r)**2

def exact_curvature():
    c=0
    for i in range(1,25):
        r=F(i,25)
        bound=2*r/(1-r)**2
        assert curvature_term(r,F(-1))==bound
        for j in range(-40,41):
            assert abs(curvature_term(r,F(j,40)))<=bound
            c+=1
    r=F(3,8)
    assert 3*(1-r)**2*(1-r*r)>1
    assert r*r/(1-r*r)**2+2*r/((1-r)*(1-r*r))<3
    return c

def cinterval(q,K):
    low=sum(2*q**(2*k-1)/(1-q**(2*k-1))**2 for k in range(1,K+1))
    high=low+2*q**(2*K+1)/((1-q)**2*(1-q*q))
    return low,high

def det(A):
    if not A:
        return F(1)
    return sum((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]])
               for j in range(len(A)))

def psd(A):
    n=len(A)
    return all(det([[A[i][j] for j in S] for i in S])>=0
               for k in range(1,n+1) for S in combinations(range(n),k))

def exact_transfer():
    c=0
    for r in (F(1,3),F(1,8),F(3,10),F(1,100)):
        u,_=cinterval(r,5)
        for m in range(2,7):
            _,h=cinterval(r**(m*m),3)
            assert m*m*h<u
            c+=1
    Q=[F(1,4),F(1,16),F(1,64)]
    for w in range(1,13):
        # A small rational positive residual, not necessarily diagonal.
        U=[[F(1,5),F(w,37),F(1,4)],[F(2,9),F(1,9),F(w,39)]]
        X=[[sum(row[i]*row[j] for row in U) for j in range(3)] for i in range(3)]
        hi=[cinterval(q,5)[1] for q in Q]
        assert psd(X)
        assert psd([[(F(1,hi[i]) if i==j else 0)-2*X[i][j] for j in range(3)] for i in range(3)])
        for M in ((1,2,3),(4,2,1),(1,1,1),(5,4,2)):
            hh=[cinterval(q**(m*m),5)[1] for q,m in zip(Q,M)]
            assert psd([[(F(1,hh[i]) if i==j else 0)-2*X[i][j]*M[i]*M[j] for j in range(3)] for i in range(3)])
            c+=1
    return c

def theta_trunc(s,u):
    return 1+2*sum(exp(-s*k*k)*cos(k*u) for k in range(1,5))

def check_integrals():
    rng=Random(414)
    ncases=0
    eps=.01
    cut=9
    N=int(2*cut/eps)
    assert N%2==0
    for rank1_dimension in range(1,5):
        for rep in range(9):
            n=rank1_dimension
            s=[rng.randint(4,24)/4 for _ in range(n)]
            col=[rng.randint(-8,8)/4 for _ in range(n)]
            b=[rng.randint(0,16)*pi/8 for _ in range(n)]
            direct=sum(exp(-sum(s[i]*k*k for i,k in enumerate(ks))
                           -.5*sum(col[i]*k for i,k in enumerate(ks))**2)
                       *cos(sum(b[i]*k for i,k in enumerate(ks)))
                       for ks in product(range(-4,5),repeat=n))
            total=0.0
            for j in range(N+1):
                x=-cut+j*eps
                z=exp(-x*x/2)/sqrt(2*pi)
                for i in range(n):
                    z*=theta_trunc(s[i],b[i]+col[i]*x)
                total+=z*(1 if j in (0,N) else (4 if j%2 else 2))
            approx=total*eps/3
            assert abs(direct-approx)<2e-9,(n,direct,approx)
            ncases+=1
    return ncases

if __name__=="__main__":
    print("PASS exact scalar curvature, exact rectangle transfer, numeric Gaussian checks:",
          exact_curvature(),exact_transfer(),check_integrals())
