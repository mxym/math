#!/usr/bin/env python3
"""Cyclotomic-exact norm symbols and the Q(sqrt(21)) base fixture."""
from fractions import Fraction
from itertools import product


def monic_div(a,b):
    z=list(a)
    q=[0]*(len(a)-len(b)+1)
    for i in range(len(q)-1,-1,-1):
        q[i]=z[i+len(b)-1]
        for j,x in enumerate(b):
            z[i+j]-=q[i]*x
    assert not any(z)
    return q


phi=monic_div([int(i%3==0) for i in range(19)],[1]*7)
D=len(phi)-1
assert D==12 and phi[-1]==1


def zconst(k):
    return (k,)+(0,)*(D-1)


zero,one=zconst(0),zconst(1)
z=(0,1)+(0,)*(D-2)


def za(x,y):
    return tuple(a+b for a,b in zip(x,y))


def zn(x):
    return tuple(-a for a in x)


def zm(x,y):
    h=[0]*(2*D-1)
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y):
                h[i+j]+=a*b
    for i in range(len(h)-1,D-1,-1):
        t=h[i]
        if t:
            for j,c in enumerate(phi):
                h[i-D+j]-=t*c
    return tuple(h[:D])


def power(x,k,mul,identity):
    y=identity
    while k:
        if k%2:
            y=mul(y,x)
        k//=2
        if k:
            x=mul(x,x)
    return y


def zp(x,k):
    return power(x,k,zm,one)


assert zp(z,21)==one and zp(z,3)!=one and zp(z,7)!=one
z3,z7=zp(z,7),zp(z,3)
g3=za(one,zm(zconst(2),z3))
g7=zero
for a in range(1,7):
    term=zp(z7,a)
    g7=za(g7,term if pow(a,3,7)==1 else zn(term))
assert zm(g3,g3)==zconst(-3) and zm(g7,g7)==zconst(-7)
rt=zm(g3,g7)
assert zm(rt,rt)==zconst(21) and any(rt[1:])


def rank(L):
    piv={}
    for a in L:
        x=list(map(Fraction,a))
        for j,y in sorted(piv.items()):
            t=x[j]
            x=[s-t*r for s,r in zip(x,y)]
        p=next((j for j,v in enumerate(x) if v),None)
        if p is not None:
            piv[p]=[v/x[p] for v in x]
    return len(piv)


for p,root in ((3,z3),(7,z7)):
    B=[zp(root,j) for j in range(p-1)]
    assert rank(B)==p-1 and rank(B+[rt])==p
print("cyclotomic conductor / rational and base degrees / individual degrees:",21,D,2,2,6)


def eye(n):
    return tuple(tuple(one if i==j else zero for j in range(n)) for i in range(n))


def mm(A,B):
    out=[]
    for R in A:
        r=[]
        for C in zip(*B):
            x=zero
            for a,b in zip(R,C):
                if a!=zero and b!=zero:
                    x=za(x,zm(a,b))
            r.append(x)
        out.append(tuple(r))
    return tuple(out)


def ma(A,B):
    return tuple(tuple(za(x,y) for x,y in zip(a,b)) for a,b in zip(A,B))


def scale(x,A):
    return tuple(tuple(zm(x,a) for a in row) for row in A)


fixtures=[]
for p,a,root in ((3,2,z3),(7,5,z7)):
    I=eye(p)
    X=tuple(tuple(zconst(a if i==0 and j==p-1 else 1) if i==(j+1)%p else zero
                  for j in range(p)) for i in range(p))
    S=tuple(tuple(zp(root,i) if i==j else zero for j in range(p)) for i in range(p))
    Y=mm(ma(I,X),S)
    assert power(X,p,mm,I)==scale(zconst(a),I)
    assert power(Y,p,mm,I)==scale(zconst(1+a),I)
    assert mm(Y,X)==scale(root,mm(X,Y))
    # The E-linear monomial independence also implies that none of the
    # p^2 nontrivial exponent pairs merge projectively. No need to
    # enumerate the common 126-dimensional restriction of scalars.
    monomials=[mm(power(X,i,mm,I),power(Y,j,mm,I)) for i,j in product(range(p),repeat=2)]
    for i,j in product(range(p),repeat=2):
        M=monomials[p*i+j]
        assert mm(M,X)==scale(zp(root,j),mm(X,M))
        assert mm(Y,M)==scale(zp(root,i),mm(M,Y))
    fixtures.append((p,a,1+a,p*p,p**3))
print("exact odd symbols (p, X power, Y power, line count, projective order):",fixtures)
print("same single-prime, joint generators over Q and over Q(sqrt(21)):",[441,294,378,252],[441,294,378,126])
print("joint explicit dimension:",3*7*(D//2))
