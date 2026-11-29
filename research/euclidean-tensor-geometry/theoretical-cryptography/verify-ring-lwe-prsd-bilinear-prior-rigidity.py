#!/usr/bin/env python3
"""Finite exact algebra checks for the bilinear prior note."""
from fractions import Fraction as F
from itertools import product
from random import Random


def tp(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in tp(b)] for row in a]


def add(a,b):
    return [[x+y for x,y in zip(row,col)] for row,col in zip(a,b)]


def sc(k,a):
    return [[k*x for x in row] for row in a]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def identity(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def det(a):
    a = [[F(x) for x in row] for row in a]
    d = F(1)
    for j in range(len(a)):
        i = next((i for i in range(j,len(a)) if a[i][j]), None)
        if i is None:
            return F(0)
        if i!=j:
            a[i],a[j]=a[j],a[i]
            d=-d
        p=a[j][j]
        d*=p
        for i in range(j+1,len(a)):
            z=a[i][j]/p
            for k in range(j+1,len(a)):
                a[i][k]-=z*a[j][k]
    return d


def determinants():
    count=0
    # One real product and one complex product; isometric latent changes
    # and extra unused left/right coordinates do not change the determinant.
    for w,x,y,lam in product(range(-2,3), repeat=4):
        if lam < 0:
            continue
        a=[[2*w,0,0,0], [0,3*x,3*y,0], [0,3*y,-3*x,0]]
        b=[a[2]+[0], [0]*5, [-z for z in a[0]]+[0], a[1]+[0]]
        s=1+lam*4*w*w
        t=1+lam*9*(x*x+y*y)
        assert det(add(identity(4),sc(lam,mm(b,tp(b))))) == s*t*t
        count+=1
    return count


def mixed():
    def identity_check(u,v):
        a,d=mm(u,tp(u)),mm(v,tp(v))
        cross=mm(u,tp(v))
        j=add(cross,tp(cross))
        def fourth(t):
            f=mm(t,tp(t))
            return trace(mm(f,f))
        coef=(fourth(add(u,v))+fourth(add(u,sc(-1,v))))/F(2) - fourth(u)-fourth(v)
        formula=2*trace(mm(a,d))+trace(mm(j,j))
        assert coef==formula
        assert trace(mm(a,d)) == sum(x*x for r in mm(tp(u),v) for x in r)
        assert trace(mm(j,j)) == sum(x*x for r in j for x in r)
        if coef == 0:
            assert not any(x for r in cross for x in r)
            assert not any(x for r in mm(tp(u),v) for x in r)
        return int(coef == 0)
    r=Random(17)
    zeros=0
    for _ in range(351):
        u=[[r.randrange(-2,3) for j in range(3)] for i in range(4)]
        v=[[r.randrange(-2,3) for j in range(3)] for i in range(4)]
        zeros+=identity_check(u,v)
    for a,b in product(range(-4,5),repeat=2):
        zeros+=identity_check([[a,0],[0,0]],[[0,0],[0,b]])
    assert zeros>=81
    return 432,zeros


def algebra_grams():
    # Ordered by increasing degree, monic polynomials.
    cases = [
        ((-2,0,1),False,((2,0),(0,4))),
        ((1,0,1),True,((2,0),(0,2))),
        ((1,0,0,0,1),True,tuple(tuple(4*int(i==j) for j in range(4)) for i in range(4))),
        ((1,0,-1,0,1),True,((4,0,2,0),(0,4,0,2),(2,0,4,0),(0,2,0,4))),
    ]
    count=0
    for f,cm,expected in cases:
        n=len(f)-1
        basis=identity(n)
        def mul(x,y):
            z=[F(0)]*(2*n-1)
            for i,j in product(range(n),repeat=2):
                z[i+j]+=x[i]*y[j]
            for i in range(2*n-2,n-1,-1):
                for j in range(n):
                    z[i-n+j]-=z[i]*f[j]
            return z[:n]
        yinverse=[-F(f[j+1],f[0]) for j in range(n)] if cm else None
        # f(Y)=0 gives Y * Y^{-1}=1 in the CM fixtures.
        if cm:
            assert mul(basis[1],yinverse)==basis[0]
        invpowers=[basis[0]]
        for i in range(1,n):
            invpowers.append(mul(invpowers[-1],yinverse) if cm else basis[i])
        def algtrace(x):
            return sum(mul(x,b)[i] for i,b in enumerate(basis))
        g=tuple(tuple(algtrace(mul(x,y)) for y in invpowers) for x in basis)
        assert g==expected
        assert all(det([r[:i] for r in g[:i]])>0 for i in range(1,n+1))
        count+=n*n
    return count


if __name__ == "__main__":
    print("PASS block determinants / mixed trace / Gram:", determinants(), mixed(), algebra_grams())
