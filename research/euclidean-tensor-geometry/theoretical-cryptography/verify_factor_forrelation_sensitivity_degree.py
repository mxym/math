#!/usr/bin/env python3
"""Exact finite checks for bilateral Forrelation sensitivity clipping.
The paper's continuous estimates, not finite checking, prove the theorem.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")

def polyeval(p,x):
    a=Q(0)
    for f in reversed(p):
        a=a*x+f
    return a

@lru_cache(None)
def cheb(m):
    if m==0:
        return (1,)
    if m==1:
        return (0,1)
    p=cheb(m-1)
    a=[0]+[2*x for x in p]
    for i,x in enumerate(cheb(m-2)):
        a[i]-=x
    return tuple(a)

@lru_cache(None)
def sine_quot(m):
    # sin(m arcsin t)=(-1)^((m-1)/2) T_m(t) for m odd.
    t=cheb(m)
    assert all(x==0 for x in t[::2])
    return tuple(Q((-1)**((m-1)//2)*z,m) for z in t[1::2])

@lru_cache(None)
def fejer(m):
    # Independently expand the square as a cosine sum; polynomial in t².
    # T_j(1-2t²) recurrence performed directly in the t² variable.
    acc=[0]*m
    acc[0]=m
    old=[]
    now=[1]
    for j in range(1,m):
        if j==1:
            new=[1,-2]
        else:
            new=[0]*(j+1)
            for i,x in enumerate(now):
                new[i]+=2*x
                new[i+1]-=4*x
            for i,x in enumerate(old):
                new[i]-=x
        old,now=now,new
        for i,x in enumerate(now):
            acc[i]+=2*(m-j)*x
    return tuple(Q(x,m*m) for x in acc)

@lru_cache(None)
def compare_squared(m):
    b=sine_quot(m)
    p=[Q(0)]*m
    for i,x in enumerate(b):
        for j,y in enumerate(b):
            p[i+j]+=x*y
    assert tuple(p)==fejer(m)

@lru_cache(None)
def integral(m,L2):
    return tuple(a/Q((2*j+1)*L2**j) for j,a in enumerate(fejer(m)))

def clip(m,L2,t):
    return t*polyeval(integral(m,L2),t*t)

def dclip(m,L2,t):
    return polyeval(fejer(m),t*t/L2)

count_s=0
for m in (1,3,5,7,11,19,27):
    compare_squared(m)
    for i in range(-27,28):
        t=Q(i,27)
        A=polyeval(sine_quot(m),t*t)
        assert A*A==dclip(m,1,t)
        assert 0<=A*A<=1
        assert 1-A*A<=3*m*m*t*t
        if t:
            assert A*A*m*m*t*t<=1
        assert abs(clip(m,1,t))<=Q(2,m)
        assert abs(t-clip(m,1,t))<=m*t*t
        count_s+=1

def transpose(A):
    return list(zip(*A))
def mv(A,x):
    return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def W(n):
    assert n==isqrt(n)**2 and n&(n-1)==0
    return [[Q((-1)**((i&j).bit_count()),isqrt(n)) for j in range(n)] for i in range(n)]
def mixed(n):
    H=W(n)
    # A = H D P with a rational contraction D and nonsymmetric permutation.
    A=[[H[i][(7*j+1)%n]*Q((j%5)+1,5) for j in range(n)] for i in range(n)]
    assert (7%n)%2 or n==1
    cols=transpose(A)
    assert all(dot(c,d)==(Q((i%5)+1,5)**2 if i==j else 0)
               for i,c in enumerate(cols) for j,d in enumerate(cols))
    return A
def bilateral(A,m,x,y):
    n=len(A)
    C=mv(A,y)
    D=mv(transpose(A),x)
    f=dot(x,C)/n
    b=(dot(x,tuple(clip(m,n,z) for z in C))+
       dot(y,tuple(clip(m,n,z) for z in D)))/n-f
    return f,b

def formal_dual_clipped(m,n,t,dt):
    # Differentiate the factored odd polynomial by Horner over Q[e]/e².
    b=t*t
    db=2*t*dt
    acc=der=Q(0)
    for z in reversed(integral(m,n)):
        acc,der=acc*b+z,der*b+acc*db
    return der*t+acc*dt

def check_ab(A,m,x,y,one_coordinate_only):
    n=len(A)
    L=isqrt(n)
    K=Q(L,m)
    f,b=bilateral(A,m,x,y)
    assert abs(f)<=1
    assert abs(b-f)<=2/K
    count=0
    for M,u,v in ((A,x,y),(transpose(A),y,x)):
        C=mv(M,v)
        D=mv(transpose(M),u)
        for i in range(1 if one_coordinate_only else n):
            direct=(clip(m,n,C[i])+
                    sum(vj*formal_dual_clipped(m,n,Dj,Mij) for vj,Dj,Mij in zip(v,D,M[i]))-C[i])/n
            canceled=(clip(m,n,C[i])-
                      sum(Mij*vj*(1-dclip(m,n,Dj)) for Mij,vj,Dj in zip(M[i],v,D)))/n
            assert canceled==direct
            assert abs(canceled)<=2*K/n+2/(K*L)
            u0=list(u)
            u1=list(u)
            u0[i]=-1
            u1[i]=1
            sec=(bilateral(M,m,u1,v)[1]-bilateral(M,m,u0,v)[1])/2
            assert abs(sec)<=2*K/n+2/(K*L)
            count+=1
    return count

rng=Random(827711)
count_b=0
for A in (W(4),mixed(4)):
    for t in product((Q(-1),Q(1)),repeat=8):
        count_b+=check_ab(A,5,t[:4],t[4:],False)
for n,m in ((16,7),(64,9)):
    for A in (W(n),mixed(n)):
        for i in range(11):
            x,y=[tuple(Q(rng.randrange(-9,10),9) for _ in range(n)) for _ in range(2)]
            if i==0:
                x=y=(Q(1),)*n
            count_b+=check_ab(A,m,x,y,True)

count_amp=0
for m in (9,33,129,257):
    den=clip(m,1,Q(1))
    assert den>=Q(1,8*m)
    for u in (Q(-1),Q(-2,3),Q(-1,8),Q(0),Q(1,16),Q(1,4),Q(2,3),Q(1)):
        b=clip(m,1,u)/den
        assert -1<=b<=1
        assert 0<=dclip(m,1,u)/den<=8*m
        if u:
            assert 1-abs(b)<=8/Q(m*abs(u))
        if m==257 and abs(u)>=Q(1,8):
            assert abs(b)>=Q(3,4)
        count_amp+=1

# Three-fold contrasting promise: x=z=(1,...,1) concentrates at y_0.
for n in (4,16,64):
    H=W(n)
    k=mv(H,(1,)*n)
    assert k==(isqrt(n),)+(0,)*(n-1)
    for s in (-1,1):
        y=[s]+[rng.choice((-1,1)) for _ in range(n-1)]
        assert sum(a*b*a for a,b in zip(k,y))==s*n

print("PASS",count_s,"rational kernel checks;",count_b,
      "analytic and discrete derivative pairs;",count_amp,
      "exact amplifier values; three-fold one-bit contrast")
