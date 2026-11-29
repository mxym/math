#!/usr/bin/env python3
"""Exact finite controls for Frobenius cycles, formal products and radical indices."""
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from math import gcd, lcm


def matmul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def shift(V,perm,powers):
    W=[[0,0] for _ in V]
    for j in range(2):
        for i in range(len(V)):
            W[i][perm[j]] += powers[j]*V[i][j]
    return W

def det(A):
    return A[0][0] if len(A)==1 else A[0][0]*A[1][1]-A[0][1]*A[1][0]

def solve(A,v):
    d=det(A)
    assert d
    if len(A)==1: return [Fraction(v[0],d)]
    return [Fraction(A[1][1]*v[0]-A[0][1]*v[1],d),
            Fraction(A[0][0]*v[1]-A[1][0]*v[0],d)]

def check(p,z,perm,M,A):
    n=len(M)
    q=[p**a for a in z]
    if perm==(0,1):
        T=M
        rhs=A
        powers=q
    else:
        T=matmul(M,M)
        rhs=[[a+b for a,b in zip(x,y)] for x,y in zip(A,matmul(M,shift(A,perm,q)))]
        powers=[q[0]*q[1]]*2
    d=1
    B=[[0,0] for _ in range(n)]
    for j in range(2):
        H=[[int(k==i)-powers[j]*T[i][k] for k in range(n)] for i in range(n)]
        d *= abs(det(H))
        x=solve(H,[a[j] for a in rhs])
        for i in range(n): B[i][j]=x[i]
    assert d%p
    frac=[a for row in B for a in row]
    assert all((a*d).denominator==1 for a in frac)
    assert B==[[a+b for a,b in zip(x,y)] for x,y in zip(A,matmul(M,shift(B,perm,q)))]

    # Independently iterate the one-step normalized unit series on the
    # original input substitution, then check the claimed rational power.
    limit=8
    one={(0,0):1}
    def times(U,V):
        W={}
        for (a,b),v in U.items():
            for (c,e),w in V.items():
                if a+b+c+e<limit:
                    key=(a+c,b+e)
                    W[key]=(W.get(key,0)+v*w)%p
        return {k:v for k,v in W.items() if v}
    def exp(U,e):
        if e<0:
            # Invert by the exact truncated geometric series.
            W={a:-c%p for a,c in U.items() if a!=(0,0)}
            cur=one
            R=dict(one)
            for _ in range(1,limit):
                cur=times(cur,W)
                for a,c in cur.items():
                    R[a]=(R.get(a,0)+c)%p
            U,e={k:c for k,c in R.items() if c},-e
        R=one
        while e:
            if e&1:R=times(R,U)
            U=times(U,U)
            e//=2
        return R
    def sub(U):
        W={}
        for (a,b),c in U.items():
            t=[0,0]
            t[perm[0]]=a*q[0]
            t[perm[1]]=b*q[1]
            if sum(t)<limit: W[tuple(t)]=c
        return W
    F=[{(0,0):1,(1,0):p-1},{(0,0):1,(0,1):p-1}]
    def unit(v):
        return times(exp(F[0],v[0]),exp(F[1],v[1]))
    labels=[unit(row) for row in A]
    def step(Y):
        V=[]
        H=list(map(sub,Y))
        for i in range(n):
            U=labels[i]
            for j in range(n):
                U=times(U,exp(H[j],M[i][j]))
            V.append(U)
        return V
    Y=[one]*n
    for _ in range(limit): Y=step(Y)
    assert step(Y)==Y
    for i in range(n):
        assert exp(Y[i],d)==unit([int(x*d) for x in B[i]])
    D=lcm(*(x.denominator for x in frac))
    W=[tuple(int(x*D) for x in row) for row in B]
    cols=W+[(D,0),(0,D)]
    index=D*D//reduce(gcd,(a*e-b*c for (a,b),(c,e) in combinations(cols,2)))
    explicit=0
    if D<=80:
        residues={tuple(sum(W[i][j]*u[i] for i in range(n))%D for j in range(2))
                  for u in product(range(D),repeat=n)}
        assert len(residues)==index
        explicit=len(residues)
    return B,explicit,index

C=I=S=0
mats=[([[m]], [a]) for m,a in product((-2,-1,0,1,2),((1,-1),(0,2)))]
mats += [([[2,0],[1,-1]],[[1,0],[-1,1]]),
         ([[0,1],[0,0]],[[1,2],[0,-1]]),
         ([[1,-2],[3,1]],[[1,2],[2,-3]]),
         ([[-2,1],[2,-1]],[[-1,2],[1,1]])]
for p,z,perm,(M,A) in product((2,3,5),((1,1),(1,2),(3,1)),((0,1),(1,0)),mats):
    B,m,k=check(p,z,perm,M,A)
    C+=1
    I+=bool(m)
    S+=m
B,_,k=check(2,(1,3),(1,0),[[2]],[[1,0]])
assert B==[[Fraction(-1,63),Fraction(-4,63)]] and k==63
print("Exact divisor/formal unit panels / enumerated indices / enumerated residues:",C,I,S)
print("Nontrivial finite period-two toy index:",k)
