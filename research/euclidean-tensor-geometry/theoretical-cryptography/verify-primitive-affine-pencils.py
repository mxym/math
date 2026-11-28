#!/usr/bin/env python3
"""Exact smoke checks for primitive affine pencils and the d+1 simplex limit."""
from itertools import combinations
from math import gcd
from random import Random
from sympy import Matrix, Rational, ZZ, eye, ones, zeros, floor
from sympy.matrices.normalforms import smith_normal_decomp

def pencil(B):
    d,m=B.shape
    if m<d or (m==d and B.det()):return None
    D,U,V=smith_normal_decomp(B,domain=ZZ)
    assert D==U*B*V
    ell=min(d+1,m)
    Q=eye(m)
    Q[:ell,:ell]=zeros(ell)
    for j in range(ell):Q[(j+1)%ell,j]=1
    pad=D.col_join(zeros(m-d,m))
    N=Q.T*pad
    assert N**ell==zeros(m)
    left=eye(m);left[:d,:d]=U.inv()
    C0=left*Q*V.inv()
    top=C0[:d,:]
    assert all(x.q==1 for x in C0)
    values=[]
    for n in range(d+1): # determinant degree at most d
        X=(n*B+top).col_join(C0[d:,:])
        values.append(X.det())
    assert values[0] in (-1,1) and set(values)=={values[0]}
    return top,C0[d:,:]

def leading_pd(A):
    return all(A[:i,:i].det()>0 for i in range(1,A.rows+1))

def simplex(rng):
    trials=0
    for d in range(1,7):
        E=ones(d,d)
        J=eye(d)+E
        target=eye(d+1)-ones(d+1,d+1)/(d+1)
        for _ in range(14):
            R=zeros(d)
            for i in range(d):
                for j in range(i,d):
                    R[i,j]=Rational(rng.randrange(1,8) if i==j else rng.randrange(-7,8),rng.randrange(1,8))
            G=(R*J*R.T).inv()
            Gamma=1+d*max(abs(x) for x in G)
            for n in (7,61,293):
                A=zeros(d)
                for i in range(d):
                    if i+1<d:A[i+1,i]=1
                    for j in range(i,d):A[i,j]=floor(n*R[i,j]+Rational(1,2))
                e=eye(d)[:,0]
                assert abs(e.row_join(A[:,:d-1]).det())==1
                C=A.row_join(e-A*ones(d,1))
                assert gcd(*(int(C[:,cols].det()) for cols in combinations(range(d+1),d)))==1
                Z=C.T*G*C/n**2
                delta=Gamma*(d*(d+1)+1)/n
                bd=2*delta+delta**2
                assert leading_pd(target-Z+bd*eye(d+1))
                assert leading_pd(Z-target+bd*eye(d+1))
                trials+=1
    return trials

def main():
    rng=Random(684105)
    count=[0,0,0]
    for d in range(1,6):
        for m in range(d,d+3):
            for trial in range(14):
                r=rng.randrange(d+1)
                L=Matrix(d,r,lambda i,j:rng.randrange(-9,10))
                R=Matrix(r,m,lambda i,j:rng.randrange(-9,10))
                B=L*R
                out=pencil(B)
                if out is None:
                    assert m==d and B.det()!=0
                    count[0]+=1
                else:
                    count[1]+=1
                    E,F=out
                    for t in (-17,-2,0,4,31):
                        assert abs((t*B+E).col_join(F).det())==1
                        count[2]+=1
    print("PASS square obstructions / affine pencils / integer fibers:",*count)
    print("PASS coherent simplex shape and generation cases:",simplex(rng))

if __name__=="__main__":
    main()
