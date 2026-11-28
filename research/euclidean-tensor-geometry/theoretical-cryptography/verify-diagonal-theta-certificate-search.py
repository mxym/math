#!/usr/bin/env python3
"""Small exact and numerical diagnostics for theta certificate search."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, exp, factorial, log, pi
from random import Random

def exp_lower(s,k=12):
    return sum(s**j/factorial(j) for j in range(k+1))

def check_scalar_bounds():
    pts=[F(1),F(9,8),F(7,5),F(19,10),F(13,5),F(3)]
    rs=[F(3,8),F(1,3),F(1,4),F(1,6),F(1,12)]
    for lo,hi,r in zip(pts,pts[1:],rs):
        assert exp_lower(lo)>1/r
        assert hi*(1+r*r)/((1-r)**3*(1+r)) < 4
    assert exp_lower(F(3))>16
    assert (1-F(1,16))**2*(1-F(1,16)**2) > F(3,4)
    assert 4*(3*F(1,16))/F(3,4)==1
    return len(rs)

def interval(q,K):
    lo=sum(2*q**(2*k-1)/(1-q**(2*k-1))**2 for k in range(1,K+1))
    hi=lo+2*q**(2*K+1)/((1-q)**2*(1-q*q))
    return lo,hi

def check_scaling():
    ct=0
    for q in (F(1,8),F(1,4),F(1,3),F(3,8),F(1,100)):
        lo,_=interval(q,5)
        for r in range(2,7):
            _,hi=interval(q**r,5)
            assert r*r*hi < lo
            ct+=1
    return ct

def det(A):
    if not A:return F(1)
    return sum((-1)**i*A[0][i]*det([row[:i]+row[i+1:] for row in A[1:]]) for i in range(len(A)))

def inverse(A):
    n=len(A)
    inp=[list(row)+[F(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        piv=next(j for j in range(i,n) if inp[j][i])
        inp[piv],inp[i]=inp[i],inp[piv]
        inp[i]=[x/inp[i][i] for x in inp[i]]
        for j in range(n):
            if j!=i:
                a=inp[j][i]
                inp[j]=[x-a*y for x,y in zip(inp[j],inp[i])]
    return [row[n:] for row in inp]

def psd(A):
    for j in range(1,len(A)+1):
        for S in combinations(range(len(A)),j):
            if det([[A[u][v] for v in S] for u in S])<0:
                return False
    return True

def check_matrix_gap():
    rng=Random(83)
    cc=0
    for n in (1,2,3):
        for _ in range(25):
            A=[[F(rng.randrange(-12,13),17) for j in range(n)] for i in range(n)]
            B=[[sum(row[i]*row[j] for row in A)+(2**(3*i) if i==j else 0)
                for j in range(n)] for i in range(n)]
            U=1+sum(abs(v) for row in B for v in row)
            e=F(1,rng.randint(5,100));g=e/16
            shifted=[[v+(g if i==j else 0) for j,v in enumerate(row)] for i,row in enumerate(B)]
            C,D=inverse(B),inverse(shifted)
            assert psd([[C[i][j]-D[i][j]-(e/(32*U*U) if i==j else 0)
                         for j in range(n)] for i in range(n)])
            cc+=1
    return cc

def check_theta_shift():
    rng=Random(204)
    cc=0
    for n in (1,2,3):
        for _ in range(16):
            d=[rng.randint(3,20)/2 for _ in range(n)]
            mat=[[float(rng.randint(-4,4))/7 for j in range(n)] for i in range(n)]
            b=[rng.randint(-6,6)*pi/7 for _ in range(n)]
            grid=list(product(range(-6,7),repeat=n))
            ex=[sum(x*y*y for x,y in zip(d,k))+sum(sum(x*y for x,y in zip(row,k))**2 for row in mat)
                for k in grid]
            phase=[cos(sum(x*y for x,y in zip(b,k))) for k in grid]
            base=sum(exp(-x)*u for x,u in zip(ex,phase))
            for e in (1e-2,1e-3):
                zz=sum(exp(-(1+e)*x)*u for x,u in zip(ex,phase))
                assert base>0 and zz>0 and abs(log(zz/base))<=29*n*e+1e-12
                cc+=1
    return cc

if __name__=="__main__":
    print("PASS exact scalar intervals, exact scale bounds, exact inverse gaps, numeric theta checks:",
          check_scalar_bounds(),check_scaling(),check_matrix_gap(),check_theta_shift())
