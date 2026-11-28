#!/usr/bin/env python3
"""Exact finite identities underlying weak quadratic/product comparisons."""
from fractions import Fraction as F
from itertools import product

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def tr(A): return tuple(zip(*A))
def bil(x,A,y): return sum(a*dot(row,y) for a,row in zip(x,A))
def matmul(A,B): return tuple(tuple(dot(a,b) for b in tr(B)) for a in A)
def support(xs): return tuple((F(w),tuple(F(x) for x in X),tuple(F(y) for y in Y)) for w,X,Y in xs)
data=(
 support([(F(1,2),(1,-2),(-1,1)),(F(1,4),(2,0),(1,-2)),(F(1,4),(-1,2),(1,0))]),
 support([(F(1,3),(1,0),(1,2)),(F(2,3),(-1,1),(-2,1))]),
 support([(F(1,2),(1,2),(0,0)),(F(1,4),(-1,-2),(1,1)),(F(1,4),(2,1),(2,0))]),
 support([(F(1,2),(0,2),(2,1)),(F(1,4),(3,1),(1,0)),(F(1,4),(1,1),(0,1))])
)
def cent(D):
    m=tuple(sum(w*x[i] for w,x,y in D) for i in range(2))
    n=tuple(sum(w*y[i] for w,x,y in D) for i in range(2))
    return [(w,tuple(z-a for z,a in zip(x,m)),tuple(z-b for z,b in zip(y,n))) for w,x,y in D]
def covariance(D,field):
    return tuple(tuple(sum(z[0]*z[field][i]*z[field][j] for z in D) for j in range(2)) for i in range(2))
DC=tuple(cent(D) for D in data)
n=4
pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
checks=0
for a in range(1,7):
    E={(i,j):((F(i+j+a,7),F(i-j,5)),(F(j-a,8),F(1,3))) for i,j in pairs}
    # Use actual paired block couplings, so the deviations may depend on the references.
    EV=F(0)
    V=F(0)
    Vbase=F(0)
    for t in product(*DC):
        p=F(1)
        for r in t: p*=r[0]
        v=sum(bil(t[i][1],E[i,j],t[j][1])-bil(t[i][2],E[i,j],t[j][2]) for i,j in pairs)
        s=sum(bil(t[i][2],E[i,j],t[j][2]) for i,j in pairs)
        EV+=p*v
        V+=p*v*v
        Vbase+=p*s*s
        for hh in (False,True):
            xx=tuple(q[2 if hh else 1] for q in t)
            U=sum(bil(xx[i],E[i,j],xx[j]) for i,j in pairs)
            A=F(0)
            for J in product((0,1),repeat=n):
                A+=sum(bil(xx[i],E[i,j],xx[j]) for i,j in pairs if J[i]!=J[j])
            assert U==A/8
        checks+=1
    assert EV==0
    pred=F(0)
    pred_base=F(0)
    for i,j in pairs:
        pred+=sum(r[0]*s[0]*(bil(r[1],E[i,j],s[1])-bil(r[2],E[i,j],s[2]))**2
                  for r,s in product(DC[i],DC[j]))
        cg,ch=covariance(DC[i],2),covariance(DC[j],2)
        zz=matmul(matmul(matmul(cg,E[i,j]),ch),tr(E[i,j]))
        pred_base+=zz[0][0]+zz[1][1]
    assert V==pred
    assert Vbase==pred_base
print('decoupled scores / paired block variances:',checks)

# Exact two-dimensional Gaussian stationarity for a rational Pythagorean family.
checks=0
for u in range(1,32):
    for v in range(u+1,35):
        t=F(u,v)
        r=2*t/(1+t*t)
        d=(1-t*t)/(1+t*t)
        assert d*d+r*r==1
        det=(1+d)**2-r*r
        assert 2*(1+d)/det==1/d
        assert 1- r*r/(1+d)==d
        A4=(1-r*r)*d*d/((det/4)**2)
        assert A4==d*d/(F(1,4)*(1+d)**2)
        assert 0<A4<=1
        checks+=1
print('Gaussian Hellinger stationary Schur cases:',checks)

# Leverage bounds used to handle cutoffs, taken over rational fourth roots.
checks=0
for a,b in product(range(2,50),repeat=2):
    ri,rj=F(1,a**4),F(1,b**4)
    Ti,Tj=F(a),F(b)
    rmax=max(ri,rj)
    assert Ti*Ti*Tj*Tj*min(ri,rj)**2<=rmax
    assert min(ri,rj)*Tj<=ri*Ti
    checks+=1
print('exact cutoff-leverage inequalities:',checks)
