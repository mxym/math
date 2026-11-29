#!/usr/bin/env python3
"""Exact finite checks for FactorFixedTwoDimensionalBQP.md."""
from fractions import Fraction as F
from itertools import product
from math import ceil,isqrt

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]


def plus(x,y):
    return x[0]+y[0],x[1]+y[1]


def scale(x,t):
    return x[0]*t,x[1]*t


def norm(x):
    return x[0]*x[0]+x[1]*x[1]


def circle(a):
    return (1-a*a)/(1+a*a), 2*a/(1+a*a)


def output():
    cnt=0
    for a,b in product((F(0),F(1,17),F(1,6),F(1,3)),
                       (F(-2),F(-1),F(-1,7),F(0),F(1,7),F(1),F(2))):
        c,s=circle(a)
        u,v=circle(-b)  # phase e^{-i beta z}
        out=plus((F(0),-s),scale((u,v),c))
        assert norm(out)/2==F(1,2)-c*s*v
        assert norm(out)/2<=(1+2*c*s)/2
        # e^{-i angle Y} sends encoded |0> to (cos,sin);
        # on the phase input the X action produces the previous formula.
        assert norm((c,s))==1
        cnt+=1
    return cnt


def sweep():
    cases=0
    for q,r,M in product((4,9,16,25),(1,3,5),(21,56,309)):
        w=circle(F(1,M))
        v=[(F(1),F(0))]*q
        common=(F(1),F(0))
        for t in range(r):
            for i in range(q):
                v[i]=mul(v[i],w)
                rc=mul(common,w)
                assert v[:i+1]==[rc]*(i+1) and v[i+1:]==[common]*(q-i-1)
                expected=sum(norm(plus(z,scale(common,-1))) for z in v)/(2*q)
                jump=norm(plus(w,(F(-1),F(0))))
                assert expected==F(i+1,2*q)*jump
                cases+=1
            common=mul(common,w)
    return cases


def budget():
    ct=0
    for m,delta,g in product((1,2,17,99,1000),
                       (F(1,4),F(1,16),F(1,10**5)),
                       (F(1,12),F(1,64),F(1,10**7))):
        siz=max(16,m,ceil(100*m/(delta*delta)))
        a=isqrt(siz)
        q=(a if a*a==siz else a+1)**2
        N=q+m
        e=min(F(1,q*q),g/(100*N),delta/10)
        M=max(10**4,ceil(1000/e))
        L=ceil(80*q/e)
        assert F(4*q,L)<=e/10
        assert F(73,M)<e/10 and F(8,M*M)<=F(1,M)
        assert g/200+F(10,M*M)<=g/50
        assert F(2,3)+g/2+N*e <=F(2,3)+g
        assert F(1,q)+e<=F(4,N)
        # The padded W overlap sqrt(q/N) is >= q/N.
        # Hence norm gap <= sqrt(2m/N) <= delta/5.
        assert F(q,N)**2<=F(q,N)
        assert F(2*m,N)<=delta*delta/25
        assert e+delta/5<=delta
        assert F(2,3)+g/3-g/32-e>F(2,3)
        assert F(1,3)-g/3+g/32+e<F(1,3)
        ct+=1
    return ct


if __name__ == "__main__":
    print("EXACT logical output convention cases",output())
    print("EXACT equalized sweep prefixes",sweep())
    print("EXACT fixed-code margin parameter sets",budget())
    print("PASS")
