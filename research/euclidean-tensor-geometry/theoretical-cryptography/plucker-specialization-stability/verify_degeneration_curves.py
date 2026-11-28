#!/usr/bin/env python3
"""Exact degeneration-curve, degree compression, and local lift fixtures."""
from fractions import Fraction as Q
from math import comb, gcd


def fixture(t):
    z=1+2*t
    f=2*z*z-1
    x=z+2*f
    y=z+4*f
    u,v=2*x*x-1,(x-y)**2
    assert (u,v)==(f*(1+8*z+8*f),4*f*f)
    assert x%2==y%2==1
    h=31 if t%31==13 else 1
    g=gcd(u,v)
    assert g==abs(f)*h
    assert gcd(v//g,u//g)==1
    # Orthogonal integer lattice is spanned by e_4 and this primitive
    # vector in the first and third coordinates.
    w=(v//g,0,-u//g,0)
    assert u*w[0]+v*w[2]==0
    assert sum(k*k for k in w)==(u*u+v*v)//(g*g)
    return f,g


def field_product(x,y):
    p=[Q(0)]*5
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            p[i+j]+=a*b
    # theta_0^3 = 2
    p[1]+=2*p[4]
    p[0]+=2*p[3]
    return tuple(p[:3])


def evaluate(poly,x):
    u=(Q(0),)*3
    for a in poly[::-1]:
        u=field_product(u,x)
        u=(u[0]+a,u[1],u[2])
    return u


def compression():
    total=0
    d=3
    for q in range(1,26):
        B=q**d
        c0=-1-2*q**3
        assert gcd(c0,q)==1
        if B==1:
            v,u=1,0
        else:
            u=pow(c0,-1,B)
            v=(1-u*c0)//B
        theta=(Q(1,B),Q(q,B),Q(0))
        # F_beta(BT) = c0 + B(3T - 3BT^2 + B^2T^3).
        inverse=[v,-3*u,3*B*u,-B*B*u]
        assert evaluate(inverse,theta)==(Q(1,B),Q(0),Q(0))
        for inputs in ((1,3,-2),(-5,7,20),(2,0,1),(1,0,0)):
            A=[0]*d
            for j,a in enumerate(inputs):
                for k in range(j+1):
                    A[k]+=a*q**(d-1-j)*comb(j,k)*(-1)**(j-k)
            # Replace beta^j/B by B^(j-1)*theta^j for j>0, and
            # A[0]/B by A[0] times the computed integral inverse.
            P=[A[0]*b for b in inverse]
            for j in range(1,d):
                P[j]+=A[j]*B**(j-1)
            assert len(P)-1<=d and evaluate(P,theta)==tuple(Q(i,q) for i in inputs)
            total+=1
    return total


def f(t):
    return 8*t*t+8*t+1


def lifts():
    good=steps=0
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67):
        roots=[z for z in range(p) if f(z)%p==0 and (16*z+8)%p]
        for a in roots:
            t,mod=a,p
            for _ in range(5):
                representative=t+mod*100
                assert fixture(representative)[1]%mod==0
                nxt=[t+k*mod for k in range(p) if f(t+k*mod)%(p*mod)==0]
                assert len(nxt)==1
                t,mod=nxt[0],p*mod
                steps+=1
        good+=bool(roots)
    return good,steps


if __name__=="__main__":
    for t in range(-220,221):
        fixture(t)
    print("exact curve specializations:",441,"; bounded-degree representations:",compression())
    print("primes with simple roots and lifted valuation panels:",*lifts())
