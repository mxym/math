#!/usr/bin/env python3
"""Independent tests of formal reinsertion, Kummer indices and torus lattice indices."""
from collections import deque
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def tr(A):
    return tuple(zip(*A))


def mulmat(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in tr(B)) for row in A)


def mulvec(A,u):
    return tuple(sum(a*b for a,b in zip(row,u)) for row in A)


def eye(d):
    return tuple(tuple(int(i==j) for j in range(d)) for i in range(d))


def invdet(A):
    n=len(A)
    B=[[F(x) for x in row]+list(I) for row,I in zip(A,eye(n))]
    det=1
    for j in range(n):
        i=next(i for i in range(j,n) if B[i][j])
        if i!=j:
            B[j],B[i]=B[i],B[j]
            det=-det
        d=B[j][j]
        det*=d
        B[j]=[a/d for a in B[j]]
        for i in range(n):
            if i!=j:
                d=B[i][j]
                B[i]=[a-d*b for a,b in zip(B[i],B[j])]
    return int(det),tuple(tuple(row[n:]) for row in B)


S=32
ONE=(1,)+(0,)*(S-1)


def embed(A):
    return tuple(A)+(0,)*(S-len(A))


def mul(A,B,p):
    V=[0]*S
    for i,a in enumerate(A):
        if a:
            for j,b in enumerate(B[:S-i]):
                V[i+j]+=a*b
    return tuple(v%p for v in V)


def inv(A,p):
    assert A[0]==1
    B=[1]+[0]*(S-1)
    for i in range(1,S):
        B[i]=-sum(A[j]*B[i-j] for j in range(1,i+1))%p
    return tuple(B)


def powseries(A,n,p):
    if n<0:
        return powseries(inv(A,p),-n,p)
    T=ONE
    while n:
        if n%2:
            T=mul(T,A,p)
        A=mul(A,A,p)
        n//=2
    return T


def powers(A,u,p):
    T=ONE
    for X,n in zip(A,u):
        T=mul(T,powseries(X,n,p),p)
    return T


def sigma(A,b):
    return tuple(A[i//b] if not i%b else 0 for i in range(S))


def formal(A,M,b,p):
    T=(ONE,)*len(A)
    q=1
    while q<S:
        Z=[sigma(X,b) for X in T]
        T=tuple(mul(Ai,powers(Z,row,p),p) for Ai,row in zip(A,M))
        q*=b
    assert T==tuple(mul(Ai,powers([sigma(X,b) for X in T],row,p),p)
                    for Ai,row in zip(A,M))
    return T


def pure():
    panels=size=equalities=0
    for p,b,M,D in (
        (2,2,((1,1),(0,2)),((1,-2),(1,1))),
        (2,2,((0,-2),(1,5)),((1,2),(2,-3))),
        (2,4,((1,1),(0,0)),((1,1),(-2,1))),
        (3,3,((2,-1),(0,1)),((2,-2),(1,3))),
        (3,9,((0,-6),(1,1)),((1,0),(-3,1))),
        (5,5,((2,-1),(0,1)),((1,2),(2,1))),
        (2,2,((2,0,1),(0,1,-1),(1,1,1)),((1,2,-1),(1,1,2)))):
        N=tr(M); m=len(N)
        T=tuple(tuple(int(i==j)-b*N[i][j] for j in range(m)) for i in range(m))
        det,I=invdet(T); a=abs(det)
        assert a%p
        Z=tuple(tuple(int(x*a) for x in row) for row in mulmat(D,I))
        assert all(x*a==z for r,s in zip(mulmat(D,I),Z) for x,z in zip(r,s))
        assert mulmat(Z,T)==tuple(tuple(a*x for x in r) for r in D)
        generators=list(tr(Z))
        allcols=generators+[(a,0),(0,a)]
        g=gcd(*(u*y-v*x for (u,v),(x,y) in combinations(allcols,2)))
        seen={(0,0)}
        todo=deque(seen)
        while todo:
            x,y=todo.popleft()
            for u,v in generators:
                q=((x+u)%a,(y+v)%a)
                if q not in seen:
                    seen.add(q)
                    todo.append(q)
        assert len(seen)==a*a//g and a%len(seen)==0
        size+=len(seen);panels+=1
        F1=embed((1,1))
        G=embed((1,2)) if p==3 else embed((1,1,1))
        A=tuple(powers((F1,G),v,p) for v in tr(D))
        Y=formal(A,M,b,p)
        for u in product((-2,-1,0,1,2),repeat=m):
            v=mulvec(I,u)
            z=mulvec(Z,u)
            assert all(a*x==y for x,y in zip(mulvec(D,v),z))
            if all(x%a==0 for x in z):
                assert powers(Y,u,p)==powers((F1,G),tuple(x//a for x in z),p)
                equalities+=1
        for i in range(m):
            u=tuple(int(j==i) for j in range(m))
            assert powers(Y,mulvec(T,u),p)==A[i]
            equalities+=1
    return panels,size,equalities


def reinsert():
    fixtures=(
        ((2,1),(0,0)),        # Fitting sublattices have index 2.
        ((0,1),(0,0)),
        ((2,1,2),(0,0,1),(0,0,0)),
        ((0,1,0),(0,0,1),(0,0,0)),
        ((2,1,0),(0,3,1),(0,0,0)),
    )
    checks=nil=0
    for N,p,b in product(fixtures,(2,3,5),(3,6)):
        if b==p:
            continue
        m=len(N)
        A=tuple(embed((1,1+(i%2),int(i%2),1)) for i in range(m))
        Y=formal(A,tr(N),b,p)
        for u in product((-1,0,1),repeat=m):
            cur=u; P=ONE
            for i in range(m):
                P=mul(P,sigma(powers(A,cur,p),b**i),p)
                cur=mulvec(N,cur)
            assert powers(Y,u,p)==mul(P,sigma(powers(Y,cur,p),b**m),p)
            nil+=not any(cur)
            checks+=1
    return checks,nil


def torus_indices():
    # Count finite multiplier kernels by a direct grid, then from matrix
    # Smith invariants. A separate conjugated coordinate plane checks the
    # primitive lattice index and its growth away from the characteristic.
    panels=growth=0
    for A in (((0,-6),(1,1)),((2,1),(1,2)),((0,-5),(1,4)),((2,0),(1,4))):
        V=eye(2)
        for n in range(1,5):
            V=mulmat(V,A)
            det,_=invdet(V)
            d1=gcd(*(x for row in V for x in row))
            d2=abs(det)//d1
            for r in (3,4,5,7,9,11):
                count=sum(all(x%r==0 for x in mulvec(V,z)) for z in product(range(r),repeat=2))
                assert count==gcd(d1,r)*gcd(d2,r)
                panels+=1
    P=((1,0,0),(1,1,0),(0,1,1))
    _,C=invdet(P)
    D=((0,-6,0),(1,1,0),(0,0,5))
    M=mulmat(mulmat(P,D),C)
    V=eye(3)
    for n in range(1,8):
        V=mulmat(V,M)
        G=mulmat(mulmat(C,V),P)
        assert G[2][:2]==(0,0)
        e,_=invdet(tuple(row[:2] for row in G[:2]))
        assert abs(e)==6**n and abs(e)//(2**n)==3**n
        growth+=1
    return panels,growth


if __name__=="__main__":
    print("Coupled pure Kummer panels / enumerated index sum / formal tests:",*pure())
    print("Singular Fitting reinsertion / nil-space evaluations:",*reinsert())
    print("Point-multiplier counts / prime-to-characteristic plane-index growth:",*torus_indices())
