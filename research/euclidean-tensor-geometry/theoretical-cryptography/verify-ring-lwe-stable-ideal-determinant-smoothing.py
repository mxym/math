#!/usr/bin/env python3
"""Exact small lattice/field and integer-certificate checks; no spectral oracles."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
import random


def t(A):
    return tuple(zip(*A))


def mul(A, B):
    return [[sum(a*b for a,b in zip(x,y)) for y in zip(*B)] for x in A]


def det(A):
    A = [[F(x) for x in row] for row in A]
    out = F(1)
    for i in range(len(A)):
        j = next((j for j in range(i,len(A)) if A[j][i]), None)
        if j is None:
            return F(0)
        if i != j:
            A[i],A[j] = A[j],A[i]
            out = -out
        out *= A[i][i]
        for j in range(i+1,len(A)):
            c = A[j][i]/A[i][i]
            for k in range(i,len(A)):
                A[j][k] -= c*A[i][k]
    return out


def factors(m):
    out={}
    p=2
    while p*p<=m:
        while m%p==0:
            out[p]=out.get(p,0)+1
            m//=p
        p+=1
    if m>1:
        out[m]=1
    return out


def divisors(m):
    div=[1]
    for p,a in factors(m).items():
        div=[u*p**i for i in range(a+1) for u in div]
    return sorted(div)


def phi(m):
    return prod(p**(a-1)*(p-1) for p,a in factors(m).items())


def mu(m):
    f=factors(m)
    return 0 if any(a>1 for a in f.values()) else (-1)**len(f)


def ram(m,c):
    return sum(d*mu(m//d) for d in divisors(gcd(m,c)))


def poly_div(FG, G):
    F0=list(FG)
    n=len(G)-1
    out=[0]*(len(F0)-n)
    for j in range(len(F0)-1,n-1,-1):
        a=F0[j]
        out[j-n]=a
        for i,b in enumerate(G):
            F0[i+j-n]-=a*b
    assert not any(F0)
    return out


def cyclo(m):
    tab={}
    for d in divisors(m):
        f=[-1]+[0]*(d-1)+[1]
        for e in divisors(d)[:-1]:
            f=poly_div(f,tab[e])
        tab[d]=f
    return tab[m]


def ppt(m):
    n=phi(m)
    I=[[F(int(i==j)) for j in range(n)] for i in range(n)]
    pol=cyclo(m)
    T=t([[int(i==j+1) for i in range(n)] if j<n-1 else
         [-u for u in pol[:-1]] for j in range(n)])
    return I,T


def pw(A,k,I):
    B=I
    for _ in range(k):
        B=mul(B,A)
    return B


def geometry():
    cases=(1,2,3,4,5,7,8,9,12,15,16,18,20,21,24,25,27,28,32,36,40,45)
    nchecks=0
    for M in cases:
        n=phi(M)
        D0=F(M**n,prod(p**(n//(p-1)) for p in factors(M)))
        G=[[ram(M,i-j) for j in range(n)] for i in range(n)]
        assert det(G)==D0
        E,T=ppt(M)
        E1=pw(T,1,E)
        Em=pw(T,M-1,E)
        assert mul(E1,Em)==E
        # Metric w=5+zeta+zeta^{-1}; twisted Gram independently from traces.
        W=[[5*E[i][j]+E1[i][j]+Em[i][j] for j in range(n)] for i in range(n)]
        Gw=[[5*ram(M,i-j)+ram(M,i-j+1)+ram(M,i-j-1)
             for j in range(n)] for i in range(n)]
        assert mul(G,W)==Gw
        assert mul(t(T),mul(Gw,T))==Gw
        NW=det(W)
        # Known nonzero principal dyadically scaled ideal J=alpha R.
        X=[[F(2*E[i][j]+E1[i][j],3) for j in range(n)] for i in range(n)]
        NJ=abs(det(X))
        GI=mul(t(X),mul(Gw,X))
        assert det(GI)==NW*D0*NJ*NJ
        # Norm of its trace dual, using the determinant of inverse Gram data.
        NI=1/(D0*NJ)
        assert det(GI)==NW/(NI*NI*D0)
        assert n**n>=D0   # shortest bound factor >=1 in these cyclotomic examples
        nchecks+=n*n
    return len(cases), nchecks


def stability_fixtures():
    rng=random.Random(747)
    total,ties=0,0
    for n in range(2,7):
        for k in range(1,n):
            for _ in range(150):
                E=[[rng.randint(-1,1) for _ in range(k)] for _ in range(n)]
                D=det(mul(t(E),E))
                supported=sum(any(r) for r in E)
                if D==1:
                    assert supported==k
                    ties+=1
                if D>0:
                    assert D>=1
                total+=1
            for ix in combinations(range(n),k):
                E=[[int(i==j) for j in ix] for i in range(n)]
                assert det(mul(t(E),E))==1
                ties+=1
                total+=1
    # D4 has no proper critical rank: for ranks 1,3 the required Gram
    # determinant has square 2^k and is nonintegral. For rank 2, D=2
    # is impossible: both squared lengths are even, so D = -c^2 mod 4.
    assert all(j*j!=2 for j in range(3)) and all(j*j!=8 for j in range(4))
    assert {(-j*j)%4 for j in range(4)}=={0,3}
    # Odd-squarefree order never has a proper transitive trace block.
    checks=0
    for M in range(1,801):
        rad=prod(factors(M))
        for b in divisors(M):
            assert (phi(M)==b*phi(M//b))==(M%(b*rad)==0)
            checks+=1
    # A simple noncyclotomic negative control: squared shortest witness
    # 2 is strictly below the squared normalized determinant sqrt(5).
    assert 2**2<5
    return total,ties,checks


def ceil_log_2(x):
    i=0
    h=F(1)
    while h<x:
        h*=2
        i+=1
    return i


def integer_smoothing():
    cases=0
    dyadic_e=F(11,4)
    dyadic_log2=F(7,10)
    assert 2*dyadic_e*dyadic_log2<4
    for n in (1,2,4,6,19,113):
        for eps in (F(1),F(1,3),F(1,2**8),F(17,2**240)):
            L=ceil_log_2(4*n/eps)
            assert 2**(L-1)<4*n/eps<=2**L
            for NI,D in [(F(1),1),(F(1,2),7),(F(35,3),4096)]:
                # Exact nth-power threshold, including the equality.
                for a2 in (4*L-F(1,3),F(4*L),4*L+F(1,3)):
                    P=a2**n *NI*NI*D
                    assert (P>=(4*L)**n*NI*NI*D)==(a2>=4*L)
                    cases+=1
    # Positive rational near-tie separation.
    tested=0
    for n in range(1,10):
        for k in range(1,n+1):
            for d in range(1,12):
                w=1+F(1,4*n*d**k)
                assert w**(2*n)<=1+F(1,d**k)
                tested+=1
    return cases,tested


if __name__=="__main__":
    print("PASS trace/twisted ideal/determinant scales:", geometry())
    print("PASS cube critical witnesses and cycle degrees:", stability_fixtures())
    print("PASS rational thickness and separation:", integer_smoothing())
