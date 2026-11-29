#!/usr/bin/env python3
"""Derivative ideals and rational Hermite projection, checked on conjugate Jordan blocks."""
import itertools as it
import math
import random
from fractions import Fraction as Q

def prod(a,b):
    C=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            C[i+j]+=x*y
    return C

def der(p,j):
    return [p[i]*math.factorial(i)//math.factorial(i-j) for i in range(j,len(p))]

def remainder(a,f):
    n=len(f)-1
    g=list(a)+[0]*max(0,n-len(a))
    for j in range(len(g)-1,n-1,-1):
        x=g[j]
        for i in range(n+1):
            g[j-n+i]-=x*f[i]
    return g[:n]

def rref(A,n):
    R=[list(map(Q,a)) for a in A]; p=[]
    for j in range(n):
        i=len(p); k=next((k for k in range(i,len(R)) if R[k][j]),None)
        if k is None:
            continue
        R[k],R[i]=R[i],R[k]; x=R[i][j];R[i]=[a/x for a in R[i]]
        for k,r in enumerate(R):
            if k!=i and r[j]:
                x=r[j];R[k]=[a-x*b for a,b in zip(r,R[i])]
        p.append(j)
    return R,p

def get_g(f,j):
    n=len(f)-1
    V=[list(reversed(remainder([0]*k+der(f,a),f)))
       for a in range(1,j+1) for k in range(n)]
    R,I=rref(V,n)
    return list(reversed(R[len(I)-1]))[:n-I[-1]] if I else list(f)

def div(a,b):
    n=len(b)-1
    R=list(a); h=[0]*(len(a)-n)
    for j in range(len(a)-1,n-1,-1):
        x=R[j]; h[j-n]=x
        for i in range(n+1):
            R[j-n+i]-=x*b[i]
    assert not any(R)
    return h

def mm(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def hermite(values,exponents,rng):
    n=sum(exponents); f=[1]
    for lam,e in zip(values,exponents):
        for z in range(e):
            f=prod(f,[-lam,1])
    G=[get_g(f,j) for j in range(n+1)]
    for j,g in enumerate(G):
        ex=[1]
        for lam,e in zip(values,exponents):
            for z in range(max(e-j,0)):
                ex=prod(ex,[-lam,1])
        assert g==ex
    eq=[]
    for j in range(n):
        q=div(G[j],G[j+1]); l=len(q)-1
        if not l:
            continue
        cols=[remainder(der([0]*k+[1],j),q) for k in range(n)]
        rhs=remainder([0,1],q) if j==0 else [0]*l
        eq+=list(zip(*cols,rhs))
    R,I=rref(eq,n)
    assert I==list(range(n)) and len(eq)==n
    S=[r[-1] for r in R]
    J=[[0]*n for i in range(n)];D=[[0]*n for i in range(n)];k=0
    for a,e in zip(values,exponents):
        for j in range(e):
            J[k+j][k+j]=D[k+j][k+j]=a
            if j+1<e:
                J[k+j][k+j+1]=1
        k+=e
    K=[[int(i==j) if i>=j else rng.randrange(-3,4) for j in range(n)] for i in range(n)]
    T,P=rref([a+b for a,b in zip(K,eye(n))],n)
    assert P==list(range(n))
    Ki=[r[n:] for r in T]
    J=mm(mm(K,J),Ki);D=mm(mm(K,D),Ki)
    found=[[0]*n for _ in range(n)]
    for a in reversed(S):
        found=mm(found,J)
        for i in range(n):
            found[i][i]+=a
    assert found==D
    return len(G),len(eq)

def derivative_panels():
    rng=random.Random(8917); panels=gcds=conditions=0
    for r in range(1,5):
        for expts in it.product(range(1,4),repeat=r):
            if sum(expts)>8:
                continue
            vals=rng.sample(range(-5,6),r)
            g,h=hermite(vals,expts,rng)
            panels+=1; gcds+=g; conditions+=h
    print("Conjugated Jordan panels / derivative ideals / Hermite conditions:",panels,gcds,conditions)

def eisenstein():
    rng=random.Random(816); full=repeatbad=0
    for n in range(1,8):
        D=[2]+[0]*(n-1)+[1]
        degree_bad=0
        for z in range(64):
            c=[2+4*rng.randrange(11)]+[2*rng.randrange(11) for j in range(n-1)]
            if z==0:
                c=[2]+[0]*(n-1)
            F=c+[1]
            assert c[0]%4==2 and not any(a%2 for a in c)
            # Observation of t^1,...,t^n has rank n since the minimal
            # polynomial's constant term is nonzero.
            obs=[remainder([0]*j+[1],F) for j in range(1,n+1)]
            assert len(rref(obs,n)[1])==n
            assert (not any(remainder(D,F)))==(F==D)
            if F==D:
                repeatbad+=1
            else:
                full+=1
    print("Eisenstein degree witnesses / prohibited same-modulus denominators:",full,repeatbad)

if __name__=="__main__":
    derivative_panels()
    eisenstein()
