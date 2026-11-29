#!/usr/bin/env python3
"""Exact nonuniform-horizon signs and independent periodic checks."""
from fractions import Fraction as F
from math import comb
from itertools import product
from sympy import Matrix, Rational, Symbol, Poly, eye, zeros, ones, interpolate


def mul(A,B):
    return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]


def return_coeff(P,N):
    d=len(P)
    b=[F(0)]
    X=[[int(i==j) for j in range(d)] for i in range(d)]
    for _ in range(N):
        X=mul(X,P)
        b.append(X[0][0])
    return b


def det_coeff(P):
    tr=sum(P[i][i] for i in range(3))
    pair=sum(P[i][i]*P[j][j]-P[i][j]*P[j][i]
             for i in range(3) for j in range(i))
    det=sum(P[0][i]*(P[1][(i+1)%3]*P[2][(i+2)%3]
              -P[1][(i+2)%3]*P[2][(i+1)%3]) for i in range(3))
    return [F(1),-tr,pair,-det]


def minor(P,N):
    a=det_coeff(P)
    f=[F(1)]
    for k in range(1,N+1):
        f.append(-sum(a[j]*f[k-j] for j in range(1,min(3,k)+1)))
    ret=return_coeff(P,N)
    g=[sum(f[i-j]*ret[j] for j in range(i+1)) for i in range(N+1)]
    return g[N]*f[N-1]-g[N-1]*f[N]


J=[[F(1,3)]*3 for i in range(3)]
Q=[[F(1,10),F(9,10),F(0)],[F(0),F(0),F(1)],[F(0),F(1),F(0)]]
R=[[F(1,3)]*3,[F(1,2),F(1,3),F(1,6)],[F(1,6),F(1,3),F(1,2)]]
def mix(a,b,x):
    return [[u*(1-x)+v*x for u,v in zip(s,t)] for s,t in zip(a,b)]

last=0
for N in range(2,61,2):
    assert minor(J,N)>0 and minor(Q,N)<0
    good=bad=F(1,2)
    while minor(mix(J,R,good),N)<=0:
        good/=2
    while minor(mix(Q,R,bad),N)>=0:
        bad/=2
    P0,P1=mix(Q,R,bad),mix(J,R,good)
    for P in [P0,P1]:
        assert all(min(a)>0 and sum(a)==1 for a in P)
        assert P[1][0]>P[2][0]
    if N<=8:
        x=Symbol('x')
        vals=[(k,minor(mix(P0,P1,F(k)),N)) for k in range(2*N)]
        dd=Poly(interpolate(vals,x),x)
        assert all(dd.eval(k)==minor(mix(P0,P1,k),N) for k in (-3,-2,2*N))
        assert dd.count_roots(0,1)>=1
        last+=1
print("Late-horizon strict sign brackets / exact algebraic isolating panels:",30,last)


def polys(P,n,mark=0):
    d=P.rows
    u=[ones(d,1)]
    for _ in range(n):
        v=[P*r for r in u]+[zeros(d,1)]
        for j in range(len(u),0,-1):
            v[j][mark]=v[j-1][mark]
        v[0][mark]=0
        u=v
    return Matrix.hstack(*u)


A=Matrix([[Rational(1,2),Rational(1,3),Rational(1,6)],
          [Rational(1,4),Rational(1,4),Rational(1,2)]])
B=Matrix([[Rational(i,4),Rational(4-i,4)] for i in [1,2,3]])
P=zeros(2).row_join(A).col_join(B.row_join(zeros(3)))
C=Matrix([[int(j==(i+1)%4) for j in range(4)] for i in range(4)])
tests=ranks=0
for P,q in [(P,2),(C,4)]:
    d=P.rows
    f=P**q
    b=[0]+[(f**j)[0,0] for j in range(1,25)]
    row=Matrix([[1,-1]+[0]*(d-2)])
    uv=[(row*P**j)[0] for j in range(45)]
    for n in range(7,33):
        pgf=polys(P,n)
        R=pgf[1:,:]-ones(d-1,1)*pgf[:1,:]
        s=d-q+1
        moments=Matrix([[sum(comb(j,k)*R[i,j] for j in range(k,n+1))
                        for k in range(1,s+1)] for i in range(d-1)])
        if n>=25:
            assert moments.rank()==R.rank()
            ranks+=1
        a,r=divmod(n-1,q)
        ch=[sum(uv[:q*i+r+1]) for i in range(a+1)]
        pt=[1]+[0]*a
        for k in range(1,s+1):
            moment=sum(comb(j,k)*(pgf[0,j]-pgf[1,j]) for j in range(k,n+1))
            assert sum(ch[i]*pt[a-i] for i in range(a+1))==moment
            pt=[sum(pt[j]*b[i-j] for j in range(i+1)) for i in range(a+1)]
            tests+=1
print("Periodic residue-convolution identities / long-window rank agreements:",tests,ranks)
