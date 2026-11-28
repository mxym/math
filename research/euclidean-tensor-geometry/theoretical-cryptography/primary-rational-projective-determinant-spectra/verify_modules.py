#!/usr/bin/env python3
"""Exact rational matrix realizations at the primary dimension endpoints."""
from fractions import Fraction
from collections import deque
from itertools import product

def eye(n):
    return tuple(tuple(int(i==j) for j in range(n))for i in range(n))

def scale(a,M):
    return tuple(tuple(a*x for x in row)for row in M)

def add(A,B):
    return tuple(tuple(x+y for x,y in zip(a,b))for a,b in zip(A,B))

def mul(A,B):
    BT=list(zip(*B))
    return tuple(tuple(sum(x*y for x,y in zip(a,b))for b in BT)for a in A)

def tensor(A,B):
    return tuple(tuple(x*y for x in a for y in b)for a in A for b in B)

def direct(A,B):
    return tuple(a+(0,)*len(B)for a in A)+tuple((0,)*len(A)+b for b in B)

def powers(A,k):
    out=eye(len(A))
    for _ in range(k):out=mul(out,A)
    return out

def pkey(A):
    r=next(x for row in A for x in row if x)
    return scale(Fraction(1,r),A)

def bareiss(A):
    m=[list(a) for a in A];n=len(A);last=1;sgn=1
    for k in range(n-1):
        j=next((j for j in range(k,n)if m[j][k]),None)
        if j is None:return 0
        if j!=k:m[k],m[j]=m[j],m[k];sgn=-sgn
        z=m[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a=m[i][j]*z-m[i][k]*m[k][j]
                q,r=divmod(a,last)
                assert r==0
                m[i][j]=q
            m[i][k]=0
        last=z
    return sgn*m[-1][-1]

def projective(G,P):
    n=len(G[0]);I=eye(n);seen={pkey(I)};todo=deque([I]);D=set()
    while todo:
        A=todo.popleft()
        det=abs(bareiss(A));assert det
        ex=[]
        for p in P:
            j=0
            while det%p==0:
                det//=p;j+=1
            ex.append(j%n)
        assert det==1
        D.add(tuple(ex))
        for B in G:
            AB=mul(A,B);z=pkey(AB)
            if z not in seen:
                seen.add(z);todo.append(AB)
    return len(seen),D

def companion(n,q):
    return tuple(tuple(int(i==j+1)+q*int(i==0 and j==n-1)
                       for j in range(n))for i in range(n))

def main():
    I=eye(2);Z=((0,-1),(1,-1));assert powers(Z,3)==I
    T=tensor(companion(3,2),I)
    S=direct(direct(I,Z),powers(Z,2))
    Y=mul(add(scale(2,eye(6)),scale(-1,T)),S)
    U=tensor(eye(3),Z)
    assert mul(Y,T)==mul(U,mul(T,Y))
    assert powers(T,3)==scale(2,eye(6)) and powers(Y,3)==scale(6,eye(6))
    R=tensor(companion(3,2),eye(3))
    W=tensor(eye(3),companion(3,6))
    counts=[]
    for G,ord_ in [((T,Y),27),((R,W),9),((direct(T,R),direct(Y,W)),27)]:
        d=len(G[0]);n,D=projective(G,(2,3))
        assert n==ord_ and D==set(product((0,d//3,2*d//3),repeat=2))
        counts.append((d,n,len(D)))
    print(f"cubic modules (dimension, group, magnitude image): {counts}")

    ps=[]
    for a,x in ((2,3),(3,4),(5,4)):
        X=((0,a),(1,0));Y=((x,-a),(1,-x))
        assert mul(X,Y)==scale(-1,mul(Y,X))
        assert powers(Y,2)==scale(x*x-a,I)
        ps.append((X,Y))
    G=tuple(tensor(tensor(A,B),C)
            for i in range(3)for A,B,C in
            [tuple((ps[j][b] if j==i else I)for j in range(3))
                       for b in (0,1)])
    n,D=projective(G,(2,7,3,13,5,11))
    assert n==64 and D==set(product((0,4),repeat=6))
    print(f"dyadic entangled sharpness: dimension 8, {n} projective and {len(D)} magnitude classes")

if __name__=="__main__":
    main()
