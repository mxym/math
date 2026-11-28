#!/usr/bin/env python3
"""Nonsplit exact chart probes over Q[sqrt(2)] at exponential vector support."""
from functools import lru_cache
from fractions import Fraction as Q
from math import comb

O=(Q(0),Q(0))
I=(Q(1),Q(0))


def R(c):
    return (Q(c),Q(0))


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def scale(a,c):
    return a[0]*c,a[1]*c


def inv(a):
    n=a[0]**2-2*a[1]**2
    assert n
    return a[0]/n,-a[1]/n


def power(a,j):
    b=I
    for _ in range(j):
        b=mul(b,a)
    return b


def linear(ray,c):
    out=O
    for u,v in zip(ray,c):
        out=add(out,scale(u,v))
    return out


def evaluate(p,x):
    s=O
    for a in reversed(p):
        s=add(mul(s,x),R(a))
    return s


rays=[(I,(Q(0),Q(1)),O),(I,(Q(0),Q(-1)),O),
      (O,O,I),(O,O,I),(O,I,O),(O,I,O)]
units=((1,0,0),(0,1,0),(0,0,1))
B0=(1,0,0)
B1=(1,1,1)
A2=(1,2,4)


def powers(N,m):
    sums=[]
    for k in range(m+1):
        v,rem=divmod(N**(k+1)-sum(comb(k+1,j)*sums[j] for j in range(k)),k+1)
        assert not rem
        sums.append(v)
    return sums


def reduce(M,cap):
    M=[[Q(x) for x in row] for row in M]
    p=0
    for j in range(cap):
        k=next((k for k in range(p,len(M)) if M[k][j]),None)
        if k is None:
            continue
        M[p],M[k]=M[k],M[p]
        t=M[p][j]
        M[p]=[x/t for x in M[p]]
        for h,row in enumerate(M):
            if h!=p and row[j]:
                t=row[j]
                M[h]=[x-t*y for x,y in zip(row,M[p])]
        p+=1
    return p,M


def solve(H,E):
    r,M=reduce([row+[e] for row,e in zip(H,E)],len(H))
    assert r==len(H)
    return [row[-1] for row in M]


def check(n):
    # One scalar T from 0,...,2^n-1 multiplies all the six chart rows.
    # The large moment comes by a telescoping closed sum, not enumeration.
    mmax=10
    S=powers(2**n,mmax)

    @lru_cache(None)
    def moment(items):
        summ=O
        d=sum(j for coeff,j in items)
        for ray in rays:
            v=I
            for coeff,j in items:
                v=mul(v,power(linear(ray,coeff),j))
            summ=add(summ,v)
        assert summ[1]==0
        return S[d]*summ[0]

    def diagnostic(U,B,D):
        m=2*D+2
        P=[moment(((U,j),(B,m-j))) for j in range(2*D+1)]
        r,_=reduce([[P[i+j] for j in range(D+1)] for i in range(D+1)],D+1)
        if r>D:
            return None
        H=[[P[i+j] for j in range(r)] for i in range(r)]
        C=solve(H,[-P[i+r] for i in range(r)])+[Q(1)] if r else [Q(1)]
        return r,C,H,P

    def infinity(U,B):
        r,C,*_=diagnostic(U,B,4)
        z=sum(c*d*moment(((U,j+k+2),(B,2*r-j-k)))
              for j,c in enumerate(C) for k,d in enumerate(C))
        return z,r

    assert infinity(units[0],B0)[0]==0
    assert infinity(units[1],B0)==(2*S[6],2)
    assert infinity(units[2],B0)==(2*S[4],1)
    assert all(infinity(U,B1)[0]==0 for U in units)
    assert diagnostic(A2,B1,1) is None and diagnostic(A2,B1,2) is None

    for A in (B0,B1,A2):
        r,C,H,P=diagnostic(A,B1,4)
        assert r=={B0:3,B1:1,A2:4}[A]
        V=[]
        rec=[]
        for U in units:
            E=[moment(((U,1),(A,j),(B1,9-j))) for j in range(r)]
            values=solve(H,E)
            v=moment(((U,2),(B1,8)))-sum(a*b for a,b in zip(E,values))
            assert v>=0
            V.append(v)
            rec.append(values)
        if A!=A2:
            assert any(V)
        else:
            assert not any(V)
            # (T-2)(T-4)(T^2-6T+7)
            assert C==[56,-90,51,-12,1]
            for ray in rays:
                B=linear(ray,B1)
                lam=mul(linear(ray,A),inv(B))
                assert evaluate(C,lam)==O
                assert [evaluate(u,lam) for u in rec]==[mul(v,inv(B)) for v in ray]


for n in (1,2,4,12,32,128):
    check(n)
print("PASS: six nonsplit projective panels through 128 Boolean positions; both missed axes and both collisions rejected, four exact algebraic representatives")
