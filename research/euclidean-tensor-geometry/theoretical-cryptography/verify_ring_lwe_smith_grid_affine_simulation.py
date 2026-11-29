#!/usr/bin/env python3
"""Synthetic Smith-grid identities, covariance trace and positive hat checks."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
import mpmath as mp
from sympy import Matrix, Rational

rng=Random(3576)


def grid():
    nh=nr=0
    for q,m,a,b in ((2,4,2,6),(3,9,9,3),(6,12,2,6),(5,10,5,10)):
        shift0=(F(1,7),F(4,9))
        active=(a,b)
        tgt=(F(2,5)/m,F(-2,7)/m)
        offs=tuple((m*(F(1,2*m)+u+v)).__floor__()%m for u,v in zip(tgt,shift0))
        uni=Counter()
        for i,j in product(range(a*m),range(b*m)):
            I=(i,j)
            x=tuple(F(2*k+1,2*s*m)+z/s for k,s,z in zip(I,active,tgt))
            out=tuple((m*(s*t+v)).__floor__()%m for s,t,v in zip(active,x,shift0))
            assert out==tuple((k+r)%m for k,r in zip(I,offs))
            uni[out]+=1
            nr+=1
            if (i+3*j)%11==0:
                for g in product(range(q),repeat=2):
                    new=tuple((m*(s*(t+F(u,q))+v)).__floor__()%m
                              for s,t,u,v in zip(active,x,g,shift0))
                    assert new==tuple((x0+(s*m//q)*u)%m for x0,s,u in zip(out,active,g))
                    nh+=1
        assert len(uni)==m*m and len(set(uni.values()))==1
    return nr,nh


def trace():
    got=0
    for s,t in ((2,6),(3,9),(10,100),(1000,10**9)):
        U=Matrix([[1,-2],[0,1]])
        V=Matrix([[1,0,1],[0,1,0],[0,0,1]])
        SV=Matrix([[s,0,0],[0,t,0]])
        D=U.inv()*SV*V.inv()
        A=Matrix([[Rational(1,999),0,5],[Rational(2,7),Rational(1,221),3],[0,2,1]])
        C=A*A.T
        M=(V.inv()*C*V.inv().T)[:2,:2]
        T=U*D*C*D.T*U.T
        assert T==Matrix.diag(s,t)*M*Matrix.diag(s,t)
        assert T.inv().trace()==M.inv()[0,0]/s**2+M.inv()[1,1]/t**2
        got+=1
    return got


def hats():
    got=0
    for M in (3,4,7,12):
        h=mp.mpf(1)/M
        for freq in (1,2,3):
            f=lambda y:1+mp.mpf(".28")*mp.cos(2*mp.pi*freq*y)
            centers=[(i+mp.mpf(".5"))*h for i in range(M)]
            A=[1+mp.mpf(".28")*mp.cos(2*mp.pi*freq*c)*mp.sin(mp.pi*freq*h)/(mp.pi*freq*h)
               for c in centers]
            acc=mp.mpf(0)
            for i,c in enumerate(centers):
                v0=A[i];v1=A[(i+1)%M]
                g=lambda x:v0+(v1-v0)*(x-c)/h
                acc+=mp.quad(lambda x:abs(g(x)-f(x)),[c,c+h/2,c+h])
            b=mp.mpf(".28")*(2*mp.pi*freq)**2*(2/mp.pi)
            assert acc<=2*h*h*b
            assert abs(sum(A)/M-1)<mp.mpf("1e-40")
            got+=1
    return got


def family():
    nr=nt=0
    for q in (2,3,6):
        m=2*q;R0=6;M0=m*R0
        for D in (((2,4),(0,6)),((3,0),(3,3)),((4,6),)):
            d=len(D)
            def F0(I):
                u=[sum(a*b for a,b in zip(row,I))%M0 for row in D]
                j,v=zip(*(divmod(x,R0) for x in u))
                w=tuple((sum(x*x for x in v)+(i+1)*sum(v))%m for i in range(d))
                return tuple((x+z)%m for x,z in zip(j,w))
            H=Counter()
            for I in product(range(M0),repeat=2):
                out=F0(I)
                H[out]+=1
                nr+=1
                if (3*I[0]+5*I[1])%23==0:
                    for g in product(range(q),repeat=2):
                        J=tuple((x+(M0//q)*y)%M0 for x,y in zip(I,g))
                        new=F0(J)
                        tilt=tuple((m//q)*sum(a*b for a,b in zip(row,g)) for row in D)
                        assert new==tuple((x+y)%m for x,y in zip(out,tilt))
                        nt+=1
            assert len(H)==m**d and len(set(H.values()))==1
    return nr,nt


if __name__=="__main__":
    mp.mp.dps=53
    print("PASS matched integer grid and shifts / rational trace / positive hats / common encoding =",
          grid(),trace(),hats(),family())
