#!/usr/bin/env python3
"""Exact trace projection and local embeddings in one nonsplit field."""
from fractions import Fraction as Q
from math import isqrt
from itertools import product

def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def tr(A):
    return sum(A[i][i] for i in range(len(A)))

def project_test():
    sets=checks=noncommuting=0
    for a,b,c,e in product(range(-2,3),repeat=4):
        if (a,b)==(c,e):
            continue
        sets+=1
        for u in (-3,-2,-1,1,2,3):
            f,g=1+a*u+b*u*u,1+c*u+e*u*u
            if f*g==0 or f==g:
                continue
            df,dg=a+2*b*u,c+2*e*u
            A=[[f,u*(g-f)],[0,g]]
            Apr=[[df,g-f+u*(dg-df)],[0,dg]]
            Ai=[[Q(1,f),u*(Q(1,g)-Q(1,f))],[0,Q(1,g)]]
            D=matmul(Apr,Ai)
            b0,b1=tr(D),tr(matmul(D,A))
            g01,g11=tr(A),tr(matmul(A,A))
            det=2*g11-g01*g01
            z,w=(g11*b0-g01*b1)/det,(2*b1-g01*b0)/det
            L=[[z+w*f,w*u*(g-f)],[0,z+w*g]]
            expect=[[Q(df,f),u*(Q(dg,g)-Q(df,f))],[0,Q(dg,g)]]
            assert L==expect and tr(L)==b0 and tr(matmul(L,A))==b1
            if matmul(D,A)!=matmul(A,D):
                noncommuting+=1
            checks+=1
    print("Moving-gauge parameter sets / trace projections / noncommuting raw derivatives:",
          sets,checks,noncommuting)

def h_lift(p,k,x,m):
    assert (x*x-m)%p==0 and (2*x)%p
    pk=p
    for _ in range(1,k):
        w=[u for u in range(x,pk*p,pk) if (u*u-m)%(pk*p)==0]
        assert len(w)==1
        x=w[0]
        pk*=p
    return x

def val(n,p,k):
    n%=p**k
    assert n
    v=0
    while n%p==0:
        v+=1
        n//=p
    return v

def cert_cases():
    count=places=witnesses=0
    M=7**2*23**2*17**2
    for j in range(48):
        N=1208+j*M
        if isqrt(N)**2==N or isqrt(2*N)**2==2*N:
            continue
        # Q(sqrt(2),sqrt(N)) is a degree-four field: independent square classes.
        for p,s0,a0,row in [(7,3,2,(1,0,0)),(23,5,14,(0,1,0)),(17,6,16,(0,0,1))]:
            for k in range(2,5):
                s=h_lift(p,k,s0,2)
                a=h_lift(p,k,a0,N)
                vals=tuple(val(x,p,k) for x in (1+s*a,1-s*a,1+a))
                assert vals==row
                assert ((1+s*a)*(1-s*a)-(1-2*N))%(p**k)==0
                witnesses+=1
            places+=1
        count+=1
    print("Nonsplit degree-four fibres / local branches / exact valuation-level checks:",
          count,places,witnesses)

def mul(A,B):
    return matmul(A,B)

def pole_and_sections():
    eye=[[1,0,0],[0,1,0],[0,0,1]]
    checks=0
    for u in range(-7,8):
        if not u:
            continue
        t=Q(u,19)
        G=[[1,t,0],[0,1+t**3,t],[0,0,1]]
        N=[[G[i][j]-eye[i][j] for j in range(3)] for i in range(3)]
        N2=mul(N,N)
        S=[[eye[i][j]+N2[i][j]/t**3 for j in range(3)] for i in range(3)]
        U=[[1,0,-1/t],[0,1,0],[0,0,1]]
        P=[[1,0,t],[0,1,0],[0,0,1]]
        assert S[0][2]==1/t and mul(S,U)==mul(U,S)==G
        assert mul(G,P)==mul(P,G) and P[0][2]==t
        checks+=1
    print("Pole-in-Jordan-chart / regular actual-kernel checks:",checks)

if __name__=="__main__":
    project_test()
    cert_cases()
    pole_and_sections()
