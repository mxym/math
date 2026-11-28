#!/usr/bin/env python3
"""Exact two-endpoint Hermite filtration and the one-wide-gap construction."""
from fractions import Fraction as Q
from math import comb
from random import Random


def translate(p,g):
    return [sum(comb(i,j)*p[i]*g**(i-j) for i in range(j,len(p)))
            for j in range(len(p))]


def xp(k,a):
    return [comb(k,j)*a**(k-j) for j in range(k+1)]


def balanced(k,g):
    a,b=k//2,(k+1)//2
    return [0]*a+xp(b,-g)


def height(p,g):
    return max(map(abs,p+translate(p,g)))


def lin_solve(A,b):
    A=[list(map(Q,row))+[Q(y)] for row,y in zip(A,b)]
    n=len(A)
    for j in range(n):
        k=next(k for k in range(j,n) if A[k][j])
        A[k],A[j]=A[j],A[k]
        v=A[j][j]
        A[j]=[t/v for t in A[j]]
        for k in range(n):
            if k!=j:
                v=A[k][j]
                A[k]=[a-v*b for a,b in zip(A[k],A[j])]
    return [row[-1] for row in A]


def nearest(x):
    y=x+Q(1,2)
    return y.numerator//y.denominator


def filtration(rng):
    profiles=columns=jets=0
    for k in range(11):
        a,b=(k+2)//2,(k+1)//2
        rows=[translate([0]*i+[1],0)[:a]+[0]*max(0,a-(i+1))
              +translate([0]*i+[1],1)[:b]+[0]*max(0,b-(i+1))
              for i in range(k+1)]
        l=lin_solve(rows,[0]*k+[1])
        B=sum(map(abs,l))
        for g in (1,2,3,13,41,200,10**6):
            p=balanced(k,g)
            assert height(p,g)<=2**k*g**((k+1)//2)
            assert p[-1]==1
            columns+=1
            for _ in range(17):
                P=[Q(rng.randrange(-30,31),rng.randrange(1,12)) for _ in range(k+1)]
                U=translate(P,g)
                H=height(P,g)
                v=[P[i]*g**i for i in range(a)]+[U[i]*g**i for i in range(b)]
                assert sum(x*y for x,y in zip(l,v))==g**k*P[-1]
                assert abs(P[-1])*g**((k+1)//2)<=B*H
                jets+=1
            profiles+=1
    return profiles,columns,jets


def wide_gap(rng):
    layouts=rounded=separations=0
    for s in range(3,50):
        for j in sorted({1,s//2,s-1}):
            f=[min(i,s-i,abs(i-j)) for i in range(s+1)]
            assert f[0]==f[s]==f[j]==0 and all(abs(a-b)<=1 for a,b in zip(f,f[1:]))
            assert 32*sum(f)>=s*s
            for G in (2,11,99,10**4,10**9):
                gaps=[0]+[G if i==j else 2 for i in range(1,s)]+[0]
                layouts+=1
                a0=[Q(0)]+[Q(rng.randrange(-50,51),100) for _ in range(s-1)]+[Q(0)]
                y=[Q(0)]+[Q(rng.randrange(-50,51),100) for _ in range(s-1)]+[Q(0)]
                delta=-sum(x*g for x,g in zip(a0,gaps))/(2*sum(f))
                a=[x+nearest(delta*v) for x,v in zip(a0,f)]
                assert a[j]==a0[j] and all((x-y).denominator==1 for x,y in zip(a,a0))
                T=sum(x*g for x,g in zip(a,gaps))
                assert abs(T)<=s
                bb=[Q(0)]
                for k in range(1,s+1):
                    bb.append(bb[-1]-a[k]*gaps[k]+T/s)
                assert bb[-1]==0
                b=[u+nearest(v-u) for v,u in zip(bb,y)]
                assert b[0]==b[s]==0
                for k in range(1,s+1):
                    assert abs(a[k]-a[k-1])<=2+abs(delta)
                    assert abs(b[k]-b[k-1]+gaps[k]*a[k])<=2
                    rounded+=1

                # For this designated half-integral coset, arbitrary integer
                # corrections still obey the telescoping separation inequality.
                A=[Q(0)]+[Q(rng.randrange(-30,31))+(Q(1,2) if k==j else 0)
                          for k in range(1,s)]+[Q(0)]
                B=[0]+[rng.randrange(-30,31) for _ in range(1,s)]+[0]
                R=max(max(abs(A[k]-A[k-1]),abs(B[k]-B[k-1]+gaps[k]*A[k]))
                      for k in range(1,s+1))
                assert Q(G,2)<=(s+2*sum(min(k,s-k) for k in range(1,s) if k!=j))*R
                separations+=1
    return layouts,rounded,separations


if __name__=="__main__":
    rng=Random(4160)
    print("Hermite panels, balanced columns, and exact leading forms:",*filtration(rng))
    print("wide-gap layouts, rounded rows, and separation panels:",*wide_gap(rng))
