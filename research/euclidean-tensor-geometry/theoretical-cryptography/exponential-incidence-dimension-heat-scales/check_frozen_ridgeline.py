#!/usr/bin/env python3
"""Rational frozen ridgeline, second derivative jet, and broadening checks."""
from fractions import Fraction as F
from random import Random

I=((1,0),(0,1))
Z=((0,0),(0,0))

def matadd(A,B):
    return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))

def scale(k,A):
    return tuple(tuple(k*a for a in x) for x in A)

def add(*M):
    R=Z
    for A in M:
        R=matadd(R,A)
    return R

def mulv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def outer(x):
    return tuple(tuple(a*b for b in x) for a in x)

def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]

def inv(A):
    d=det(A)
    assert d>0
    return scale(F(1,d),((A[1][1],-A[0][1]),(-A[1][0],A[0][0])))

def minus(x,y):
    return tuple(a-b for a,b in zip(x,y))

def vadd(*x):
    return tuple(map(sum,zip(*x)))

def smul(c,x):
    return tuple(c*a for a in x)

def trace(A):
    return A[0][0]+A[1][1]

rng=Random(10007)
panels=components=jets=large=0
for _ in range(120):
    m=rng.randrange(1,5)
    mu=[tuple(rng.randrange(-3,4) for i in range(2)) for j in range(m)]
    C=[outer(tuple(rng.randrange(-2,3) for i in range(2))) for j in range(m)]
    B1=[outer(tuple(rng.randrange(-2,3) for i in range(2))) for j in range(m)]
    B2=[add(I,outer(tuple(rng.randrange(-2,3) for i in range(2)))) for j in range(m)]
    ss=[F(rng.randrange(1,12),rng.randrange(1,6)) for i in range(2)]
    w=[F(rng.randrange(1,9),rng.randrange(1,7)) for j in range(m)]
    w=[u/sum(w) for u in w]

    def setup(s):
        Q=[inv(add(C[j],scale(s[0],B1[j]),scale(s[1],B2[j]))) for j in range(m)]
        A=add(*(scale(wj,q) for wj,q in zip(w,Q)))
        x=mulv(inv(A),vadd(*(smul(wj,mulv(q,muj)) for wj,q,muj in zip(w,Q,mu))))
        V=[mulv(q,minus(x,muj)) for q,muj in zip(Q,mu)]
        H=add(*(scale(wj,add(outer(v),scale(-1,q))) for wj,q,v in zip(w,Q,V)))
        return x,Q,V,H

    x,Q,V,H=setup(ss)
    assert vadd(*(smul(wj,v) for wj,v in zip(w,V)))==(0,0)
    for u in ((1,0),(0,1),(1,1),(-2,3),(3,-2)):
        # From exp(-q(x+tu)/2)/exp(-q(x)/2), independently expand
        # exp(t*linear+t^2*quadratic) through order two.
        J=[(-dot(qv,u),-dot(u,mulv(q,u))/2) for q,qv in zip(Q,V)]
        linear=sum(wj*a for wj,(a,b) in zip(w,J))
        quad=sum(wj*(b+a*a/2) for wj,(a,b) in zip(w,J))
        assert linear==0
        assert 2*quad==dot(u,mulv(H,u))
        jets+=1

    BB=[add(a,b) for a,b in zip(B1,B2)]
    cap=max(trace(a)+trace(b) for a,b in zip(BB,C))
    m1=max(1,max(sum(abs(t) for t in y) for y in mu))
    # Along (t,t), BB >= I and ||C+t*BB|| <= t*cap.
    # Thus a bound for ||x|| is cap*m1 and the sum of vv^T has
    # norm <= ((cap+1)*m1)^2/t^2.
    T=2*cap*((cap+1)*m1)**2+1
    for t in (T,T+1,T*5):
        y,_,_,W=setup((t,t))
        assert dot(y,y)<=(cap*m1)**2
        assert W[0][0]<0 and det(W)>0
        large+=1
    panels+=1
    components+=m
print("frozen panels / Gaussian components / directional jets / certified-large panels:",
      panels,components,jets,large)
