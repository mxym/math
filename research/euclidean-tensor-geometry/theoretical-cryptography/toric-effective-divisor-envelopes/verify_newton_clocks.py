#!/usr/bin/env python3
"""Exact archimedean shape, normalized mass, shear and support-envelope controls."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random


def qadd(a,b):return (a[0]+b[0],a[1]+b[1])
def qmul(a,b,d):return (a[0]*b[0]+d*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def qneg(a):return (-a[0],-a[1])
def qsgn(a,d):
    u,v=a
    if not u:return (v>0)-(v<0)
    if not v:return (u>0)-(u<0)
    if u*v>0:return (u>0)-(u<0)
    return ((u*u>d*v*v)-(u*u<d*v*v))*((u>0)-(u<0))

def qabs(a,d):return a if qsgn(a,d)>=0 else qneg(a)
def qmax(data,d):
    z=(0,0)
    for a in data:
        if qsgn(qadd(a,qneg(z)),d)>0:z=a
    return z
def diam(S,proj,d):
    return qmax((qabs(qadd(proj(u),qneg(proj(v))),d)
                 for u,v in combinations(S,2)),d)
def mat(X,u):return tuple(sum(a*b for a,b in zip(r,u)) for r in X)
def normalize(S):
    u=min(S)
    return {tuple(a-b for a,b in zip(v,u)) for v in S}


rng=Random(906192)
arch=mass=floorbound=shifts=0
# Two distinct archimedean conjugates, with exact non-rational
# diameters. The same synthetic factor homothety cancels in the ratio.
for d,b in ((2,3),(3,4),(5,5),(6,5),(7,5)):
    X=((b,1),(d,b))
    eig=((b,1),(b,-1))
    for s in range(75):
        S=set((rng.randrange(-20,21),rng.randrange(-20,21)) for _ in range(9))
        T={mat(X,u) for u in S}
        out=set()
        hs=[]
        for k,sgn in enumerate((1,-1)):
            def proj(u):return (u[1],sgn*u[0])
            h=diam(S,proj,d);ht=diam(T,proj,d)
            assert h!=(0,0) and ht==qmul(eig[k],h,d)
            hs.append((h,ht))
            for scale in (F(1,2),F(1,5),F(4,3)):
                A={(scale*u+91,scale*v-37) for u,v in T}
                assert diam(A,proj,d)==tuple(scale*v for v in ht)
                arch+=1
        # Ratio multipliers when both diameters may be algebraic:
        # no floats or divisions by algebraic numbers are used.
        (h0,g0),(h1,g1)=hs
        assert qmul(qmul(g0,h1,d),eig[1],d)==qmul(qmul(g1,h0,d),eig[0],d)

# A common normalized p-slope and surplus. The squared
# toric operator is n times identity on the character ring.
# Use independently a full scaled integer lattice and both real
# embeddings of sqrt(n) to test the H lower bound and scaling.
def content(S,p):
    A=normalize(S)
    if len(A)==1:raise AssertionError("nonconstant support expected")
    j=0
    while all(x%p==0 and y%p==0 for x,y in A):
        j+=1
        A={(x//p,y//p) for x,y in A}
    return j

for n,p,r in ((6,3,1),(10,5,1),(14,7,2),(22,11,2)):
    v=0
    s=n
    while s%p==0:v+=1;s//=p
    for scale in (1,p**3,p**8):
        for _ in range(35):
            S={(scale*rng.randrange(-9,10),scale*rng.randrange(-9,10)) for i in range(7)}
            j=content(S,p)
            def proj(u):return u
            def conj(u):return u[0],-u[1]
            h=qmax((diam(S,proj,n),diam(S,conj,n)),n)
            assert qsgn(qadd(h,(-p**j,0)),n)>=0
            floorbound+=1
            T={(n*x,n*y) for x,y in S}
            for e in range(v+1):
                T0={(x//p**e,y//p**e) for x,y in T}
                jt=content(T0,p)
                ht=qmax((diam(T0,proj,n),diam(T0,conj,n)),n)
                assert jt==j+v-e
                h1=tuple(F(x,p**j) for x in h)
                h2=tuple(F(x,p**jt) for x in ht)
                assert h2==tuple(s*x for x in h1)
                # Synthetic homothetic Minkowski constituents whose total
                # shape is the reduced child geometry.
                a,b=F(1,3),F(2,3)
                assert tuple(a*x+b*x for x in h2)==h2
                mass+=1

def time(S):
    s0=min(y for x,y in S);s1=max(y for x,y in S)
    return F(max(x for x,y in S if y==s1)-max(x for x,y in S if y==s0),s1-s0)

for _ in range(170):
    S={(rng.randrange(-18,19),rng.randrange(-18,19)) for _ in range(13)}
    t=time(S)
    for m in (-37,-11,-1,0,1,3,20,35):
        T={(5*(x+m*y)+111,5*y-17) for x,y in S}
        assert time(T)==t+m
        shifts+=1

def divshift(V,p):
    return {j+1:p*a for j,a in V.items()}

chains=0
for p,L in product((2,3,5,7,11),(1,2,3,7,20,48,80)):
    R={j:p**j for j in range(L)}
    S=divshift(R,p)
    total={j:R.get(j,0)-S.get(j,0) for j in range(L+1)}
    assert {j:a for j,a in total.items() if a}=={0:1,L:-p**L}
    if L>=3:
        middle=L//2
        assert min(j-middle for j in (0,L) if j>=middle)==L-middle
        chains+=1

print("Exact irrational archimedean homotheties:",arch)
print("Normalized growth controls / integer norm floors:",mass,floorbound)
print("Shear shape shifts / long-envelope finite chains:",shifts,chains)
