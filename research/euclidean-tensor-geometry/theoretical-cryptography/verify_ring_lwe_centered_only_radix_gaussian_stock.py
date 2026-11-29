#!/usr/bin/env python3
"""Exact synthetic checks of the centered Gaussian widening identities.

No random response data, cryptographic sampler, or recovery task is used.
"""
from fractions import Fraction as F
from itertools import product
from random import Random


def tr(a):
    return [list(col) for col in zip(*a)]


def mm(a,b):
    cols=tr(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def add(a,b,c=1):
    return [[x+c*y for x,y in zip(u,v)] for u,v in zip(a,b)]


def sc(c,a):
    return [[c*x for x in row] for row in a]


def inverse(a):
    n=len(a)
    A=[list(map(F,row))+i for row,i in zip(a,eye(n))]
    val=F(1)
    for i in range(n):
        p=next(j for j in range(i,n) if A[j][i])
        if p!=i:
            A[i],A[p]=A[p],A[i]
            val=-val
        z=A[i][i]
        val*=z
        A[i]=[v/z for v in A[i]]
        for j in range(n):
            if i!=j:
                k=A[j][i]
                A[j]=[v-k*w for v,w in zip(A[j],A[i])]
    return [row[n:] for row in A],val


def qf(a,x):
    return mm(mm(tr(x),a),x)[0][0]


def vector(a):
    return [[F(x)] for x in a]


def bijective_base_four(N):
    digits=[]
    while N:
        N,d=divmod(N-1,4)
        digits.append(d+1)
    return digits[::-1]


def check_radix():
    tests=list(range(1,10001))
    tests += [2**i+u for i in (64,256,1024) for u in (-17,-1,0,1,19311)]
    for N in tests:
        a=bijective_base_four(N)
        d=0
        weights=[]
        for b in a:
            assert b in (1,2,3,4)
            d=4*d+b
            weights=[2*w for w in weights]+[1]*b
        z=1
        k=0
        while z<N:
            z*=4
            k+=1
        assert len(weights)<=4*(k+1)
        assert len(weights)==sum(a)
        assert d==N==sum(x*x for x in weights)
        assert weights[-1]==1
    return len(tests)


def spd(n,rng):
    R=[[F(rng.randrange(-2,3)) for _ in range(n)] for _ in range(n)]
    return add(eye(n),mm(R,tr(R)))


def check_square_and_rejection():
    rng=Random(31)
    total,cases=0,0
    for n in (1,2,3,4):
        for _ in range(26):
            C,D=spd(n,rng),spd(n,rng)
            ci,_=inverse(C)
            di,_=inverse(D)
            T=[[F(rng.randrange(-2,3)) for _ in range(n)] for _ in range(n)]
            tt=tr(T)
            hi=add(di,mm(mm(tt,ci),T))
            H,_=inverse(hi)
            S=add(C,mm(mm(T,D),tt))
            si,_=inverse(S)
            for z,y in product([vector(rng.randrange(-3,4) for _ in range(n))
                                for __ in range(4)],repeat=2):
                y0=mm(mm(mm(H,tt),ci),z)
                lhs=qf(ci,add(z,mm(T,y),-1))+qf(di,y)
                rhs=qf(si,z)+qf(hi,add(y,y0,-1))
                assert lhs==rhs
                total+=1
            # One transparent rank-one determinant penalty.
            z=vector(rng.randrange(-3,4) for _ in range(n))
            Q=mm(z,tr(z))
            a=F(rng.randrange(1,70),7)
            N=-((-a.numerator)//a.denominator)
            target=add(eye(n),sc(a,Q))
            proposal=add(eye(n),sc(N,Q))
            k,det0=inverse(target)
            ell,det1=inverse(proposal)
            assert det1/det0==(1+N*qf(eye(n),z))/(1+a*qf(eye(n),z))
            if a>=1:
                assert det1/det0<=2
            for x in (vector(range(n)),vector(rng.randrange(-4,5) for _ in range(n))):
                exponent=qf(add(k,ell,-1),x)
                assert exponent>=0 and exponent+qf(ell,x)==qf(k,x)
                cases+=1
    return total,cases


def elementary_normalizations():
    # Apply pointwise acceptance to an abstract density-ratio example.
    ncheck=0
    Q=(F(1,11),F(4,11),F(6,11))
    A=(F(1,991),F(2,991),F(3,991))
    for eps1,eps2 in product((F(1,2),F(1),F(3,2)),repeat=2):
        w=(eps1,eps2,F(1))
        P=[x*y for x,y in zip(Q,w)]
        P=[x/sum(P) for x in P]
        rho=max(max(x/y,y/x) for x,y in zip(P,Q))
        accP=sum(x*y for x,y in zip(P,A))
        accQ=sum(x*y for x,y in zip(Q,A))
        assert 1/rho<=accP/accQ<=rho
        for x,y in zip(P,Q):
            ratio=(x/accP)/(y/accQ)
            assert 1/rho**2<=ratio<=rho**2
            ncheck+=1
    return ncheck


if __name__ == "__main__":
    print("PASS radix / conditional quadratic and determinant / normalized rejection:",
          check_radix(),check_square_and_rejection(),elementary_normalizations())
