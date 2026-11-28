#!/usr/bin/env python3
"""Exact finite audits of the dyadic coefficient-fiber rank certificate."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from random import Random

def mul_matrix(a):
    n=len(a)
    return tuple(tuple(a[(i-j)%n]*(1 if i>=j else -1) for j in range(n)) for i in range(n))

def submat(A,R,C):
    return tuple(tuple(A[i][j] for j in C) for i in R)

def detrank(M):
    M=[list(map(F,r)) for r in M]
    n=len(M); m=len(M[0]) if M else 0
    count=0; det=F(1)
    for j in range(m):
        k=next((i for i in range(count,n) if M[i][j]),None)
        if k is None:continue
        if k!=count:
            M[k],M[count]=M[count],M[k]
            det=-det
        a=M[count][j];det*=a
        for i in range(count+1,n):
            if not M[i][j]:continue
            r=M[i][j]/a
            for h in range(j,m):M[i][h]-=r*M[count][h]
        count+=1
    return (det if count==n==m else F(0)),count

def rowscols(n,g):
    h=n//(2*g)
    C=tuple(a+2*g*j for a in range(g) for j in range(h))
    R=tuple(a+g+2*g*j for a in range(g) for j in range(h))
    return R,C

def certificate(a,G):
    n=len(a)
    g=n
    for j in range(1,n):
        if a[j]:g=gcd(g,j)
    Q=mul_matrix(a)
    if g>=G:
        assert all(Q[i][j]==0 for i,j in product(range(n),repeat=2) if (i-j)%G)
        return g,0
    h=n//(2*g)
    b=tuple(a[g*(2*j+1)] for j in range(h))
    T=mul_matrix(b)
    R,C=rowscols(n,g)
    assert all((i-j)%G for i,j in product(R,C))
    U=submat(Q,R,C)
    model=tuple(tuple(T[i%h][j%h] if i//h==j//h else F(0)
                      for j in range(n//2)) for i in range(n//2))
    assert model==U
    d,r=detrank(T)
    assert d and r==h
    B0=lcm(*(x.denominator for x in map(F,b)))
    assert (d*B0**h).denominator==1 and abs(d)>=F(1,B0**h)
    assert sum(x*x for row in T for x in row)==h*sum(x*x for x in b)
    return g,h

def random_minor_fixtures():
    rng=Random(3908042)
    tests=rigid=0
    for n in (2,4,8,16,32,64):
        for g in (1<<i for i in range(n.bit_length())):
            for rep in range(7):
                a=[F(0) for _ in range(n)]
                for j in range(0,n,g):a[j]=F(rng.randrange(-8,9),rng.randrange(1,13))
                if g<n:a[g]=F(rep+1,2*rep+3)
                for G in (1<<i for i in range(n.bit_length())):
                    g2,h=certificate(a,G)
                    assert g2==g and (h>0)==(g<G)
                    tests+=1
                    if not h: continue
                    if n<=16:
                        Q=mul_matrix(a)
                        E=tuple(tuple(Q[i][j]-F(rng.randrange(-8,9),rng.randrange(1,13))
                                     if (i-j)%G==0 else Q[i][j] for j in range(n))
                                for i in range(n))
                        assert detrank(E)[1]>=n//2
                        rigid+=1
    return tests,rigid

def amat_q(alpha):
    n=len(alpha)
    A=mul_matrix(alpha)
    return tuple(tuple(sum(A[k][i]*A[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))

def sign_a_plus_b_sqrt2(a,b):
    if not b:return (a>0)-(a<0)
    if not a:return (b>0)-(b<0)
    if (a>0)==(b>0):return (a>0)-(a<0)
    s=(a*a>2*b*b)-(a*a<2*b*b)
    return s if a>0 else -s

def numerical_counts():
    rng=Random(128115)
    count=0
    for h in (1,2,4):
        for _ in range(80):
            b=tuple(F(rng.randrange(-5,6),rng.randrange(1,8)) for _ in range(h))
            if not any(b):continue
            Q=amat_q(b)
            t=Q[0][0]
            c=Q[1][0] if h==4 else F(0)
            if h==2:assert Q==((t,0),(0,t))
            if h==4:assert Q==mul_matrix((t,c,0,-c))
            d=abs(detrank(mul_matrix(b))[0])
            M=sum(abs(x) for x in b)
            assert t==sum(x*x for x in b)
            assert d and d<=M**h
            for eps in (F(1,10),F(1,5),F(2,5),F(1),F(4,3)):
                if eps>=M:continue
                if h==4:
                    k=2*sum(sign_a_plus_b_sqrt2(t-eps*eps,sign*c)>0 for sign in (1,-1))
                else:
                    k=h*int(t>eps*eps)
                assert d<=eps**(h-k)*M**k
                assert h*t<=(h-k)*eps*eps+k*M*M
                if eps<d/M**(h-1):assert k==h
                count+=1
    return count

def sharp_examples():
    k=0
    for n in (4,8,16,32,64):
        for G in (1<<i for i in range(1,n.bit_length())):
            g=G//2 if G<n else n//4
            a=[0]*n
            a[0]=5;a[g]=1;a[n-g]=-1
            Q=mul_matrix(a);R,C=rowscols(n,g)
            T=submat(Q,R,C)
            assert all(Q[i][j]==Q[j][i] for i,j in product(range(n),repeat=2))
            TT=tuple(tuple(sum(T[i][l]*T[j][l] for l in range(n//2)) for j in range(n//2))
                        for i in range(n//2))
            if G==n:assert all(TT[i][j]==2*int(i==j) for i,j in product(range(n//2),repeat=2))
            for sign in (-1,1):
                D=[[0]*n for _ in range(n)]
                for i in C:D[i][i]=5-sign
                for i,x in enumerate(R):
                    for j,y in enumerate(R):D[x][y]=5*int(x==y)-sign*TT[i][j]
                assert all(D[i][j]==0 for i,j in product(range(n),repeat=2) if (i-j)%G)
                E=tuple(tuple(Q[i][j]-D[i][j] for j in range(n)) for i in range(n))
                assert all(E[x][y]==sign*int(i==j) for i,x in enumerate(C) for j,y in enumerate(C))
                assert all(E[x][y]==sign*TT[i][j] for i,x in enumerate(R) for j,y in enumerate(R))
                assert submat(E,R,C)==T
                assert detrank(E)[1]==n//2
                k+=1
    return k


def first_cut_completion():
    zero=(F(0),F(0))
    def plus(x,y):return x[0]+y[0],x[1]+y[1]
    def neg(x):return -x[0],-x[1]
    def times(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
    def mat(a):return tuple(tuple((F(x),F(0)) for x in row) for row in a)
    def prod_(A,B):
        U=[]
        for i in range(len(A)):
            row=[]
            for j in range(len(B[0])):
                s=zero
                for k in range(len(B)):s=plus(s,times(A[i][k],B[k][j]))
                row.append(s)
            U.append(tuple(row))
        return tuple(U)
    def diff(A,B):return tuple(tuple(plus(x,neg(y)) for x,y in zip(a,b)) for a,b in zip(A,B))
    def tr(A):return tuple(zip(*A))
    I=mat(mul_matrix((1,0,0,0)))
    P=mat(mul_matrix((0,1,0,0)))
    P0=mul_matrix((0,1,0,0))
    k=0
    for a,b in product((F(1),F(-2),F(1,3)),repeat=2):
        s=1 if a*b>0 else -1
        T=mat(mul_matrix((a,b,0,0)))
        V=tuple(tuple((F(i==j,2),F(s*(P0[i][j]+P0[j][i]),4))
                      for j in range(4)) for i in range(4))
        assert prod_(V,V)==V and sum(V[i][i][0] for i in range(4))==2
        T0=prod_(T,V); P0T0=prod_(P,T0)
        L=prod_(V+T0,tuple(v+u for v,u in zip(V,P0T0)))
        assert submat(L,range(4,8),range(4))==T0
        assert submat(L,range(4),range(4,8))==P0T0
        E=diff(T,T0)
        A=prod_(tr(E),E)
        target=tuple(tuple(times((a*a+b*b,-abs(a*b)),x) for x in row) for row in diff(I,V))
        assert A==target and prod_(tr(prod_(P,E)),prod_(P,E))==A
        k+=1
    return k

if __name__=="__main__":
    print("PASS: exact fiber minors and independent full ranks:",*random_minor_fixtures(),flush=True)
    print("PASS: exact squared-singular crossing and product bounds:",numerical_counts(),flush=True)
    print("PASS: sharp symmetric signed positive-definite replacements / exact first-cut completions:",
          sharp_examples(),first_cut_completion(),flush=True)
