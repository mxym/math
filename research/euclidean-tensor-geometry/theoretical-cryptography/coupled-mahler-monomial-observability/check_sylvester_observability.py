#!/usr/bin/env python3
"""Exact finite divisor-incidence controls of the matrix Sylvester solver."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random


def plus(*terms):
    D = defaultdict(int)
    for a, B in terms:
        if a:
            for x,v in B.items():
                D[x] += a*v
    return {x:v for x,v in D.items() if v}


def pull(D,c,scale=1):
    return {(x+k)/c:scale*v for x,v in D.items()
            for k in range(c) if v}


def push(D,c):
    R = defaultdict(int)
    for x,v in D.items():
        R[(x*c)%1] += v
    return {x:v for x,v in R.items() if v}


def env(E,c):
    L=len(E)
    if c-1>L:
        return []
    S=set()
    q=c
    while True:
        E={(c*x)%1 for x in E}
        S.update(E)
        if (c-1)*q>L:
            return sorted(S)
        q*=c


def apply(B,N):
    return [plus(*((N[i][j],Bi) for i,Bi in enumerate(B)))
            for j in range(len(N))]


def solve(A,B):
    n=len(A)
    M=[[F(x) for x in row]+[F(b)] for row,b in zip(A,B)]
    for j in range(n):
        p=next(i for i in range(j,n) if M[i][j])
        M[j],M[p]=M[p],M[j]
        for i in range(j+1,n):
            if M[i][j]:
                u=M[i][j]/M[j][j]
                M[i][j:]=[x-u*y for x,y in zip(M[i][j:],M[j][j:])]
    X=[F(0)]*n
    for i in reversed(range(n)):
        X[i]=(M[i][-1]-sum(M[i][j]*X[j] for j in range(i+1,n)))/M[i][i]
    return X


def span(rows):
    """Reduced rational row-space bases, independently of solve()."""
    piv={}
    for row in rows:
        x=[F(a) for a in row]
        for j,b in sorted(piv.items()):
            if x[j]:
                u=x[j]
                x=[y-u*z for y,z in zip(x,b)]
        if any(x):
            k=next(i for i,u in enumerate(x) if u)
            x=[u/x[k] for u in x]
            for j,b in list(piv.items()):
                if b[k]:
                    piv[j]=[y-b[k]*z for y,z in zip(b,x)]
            piv[k]=x
    return tuple(tuple(x) for _,x in sorted(piv.items()))


def right(A,N):
    return [[sum(u*N[j][i] for j,u in enumerate(a)) for i in range(len(N))]
            for a in A]


def observable_rows(J,N):
    result=[]
    for _ in N:
        result+=J
        J=right(J,N)
    return span(result)


def fixtures():
    rng=Random(116515)
    mats=(
        ((0,-2),(1,5)),  # One positive conjugate < 1/2.
        ((2,-1),(1,1)),
        ((0,-6),(1,1)),  # Determinant divisible by 2 and 3.
        ((2,1,0),(0,3,1),(0,0,4)),
        ((-2,0,0),(0,1,1),(0,0,1)),
        ((1,0,0),(0,0,1),(1,1,0)),
    )
    panels=columns=noninv=zero=0
    for N,c,k in product(mats,(2,3,4,5),range(2)):
        m=len(N)
        R=[{F((j+1)*(k+1),11):rng.choice((-2,-1,1,2))} for j in range(m)]
        A=[plus((1,U),(-1,pull(V,c))) for U,V in zip(R,apply(R,N))]
        ell=[rng.choice((-1,0,1)) for _ in N]
        if c==2 or k==0:
            ell=[0]*m
        # A single atom has empty witness envelope for c>=3.
        E={F(3,13):1}
        A=[plus((1,U),(a,E)) for U,a in zip(A,ell)]
        S=env(set().union(*map(set,A)),c)
        assert all(set(U)<=set(S) for U in R)
        d=len(S)
        ix={x:i for i,x in enumerate(S)}
        B=[[0]*(d*m) for _ in range(d*m)]
        rhs=[push(X,c) for X in A]
        for j,x in enumerate(S):
            y=(c*x)%1
            for k0 in range(m):
                if y in ix:
                    B[ix[y]*m+k0][j*m+k0]+=1
                for i in range(m):
                    B[j*m+i][j*m+k0]-=c*N[k0][i]
        sol=solve(B,[U.get(x,0) for x in S for U in rhs])
        D=[{x:sol[i*m+j] for i,x in enumerate(S) if sol[i*m+j]} for j in range(m)]
        W=apply(D,N)
        r=[plus((1,Di),(-1,pull(Wi,c)),(-1,Ai))
           for Di,Wi,Ai in zip(D,W,A)]
        J=[[U.get(x,0) for U in r] for x in sorted(set().union(*map(set,r)))]
        actual=observable_rows(J,N)
        expected=observable_rows([ell],N)
        assert actual==expected
        if not any(ell):
            assert D==R
            zero+=1
        if len(actual)>len(span(J)):
            noninv+=1
        panels+=1
        columns+=m
    return panels,columns,zero,noninv


def modular_controls():
    rng=Random(441)
    panels=sing=fp=0
    for q,c,r in product((2,3,5,7),(2,3,5),range(12)):
        # Several singular matrices also have a nonnilpotent part.
        N=((1,r,0),(0,q,r),(0,0,0)) if r%2 else (
            (rng.randrange(q),rng.randrange(q),rng.randrange(q)),
            (rng.randrange(q),rng.randrange(q),rng.randrange(q)),
            (0,0,rng.randrange(q)))
        D=[{F(1,3):rng.randrange(q),F(1,7):rng.randrange(q)} for _ in N]
        D=[{x:v for x,v in A.items() if v} for A in D]
        if not any(D):
            D[0][F(1,11)]=1
        sing+=not((N[0][0]*N[1][1]-N[0][1]*N[1][0])*N[2][2]%q)
        for scale in (1,q):
            R=apply(D,N)
            cols=[plus((1,A),(-1,pull(B,c,scale))) for A,B in zip(D,R)]
            assert any(v%q for A in cols for v in A.values())
            fp+=scale==q
            panels+=1
    return panels,sing,fp


if __name__=="__main__":
    print("Sylvester panels / columns / full witnesses / strict invariant residuals:",*fixtures())
    print("Saturation panels / singular reductions / inseparable-zero scales:",*modular_controls())
