#!/usr/bin/env python3
"""Exact low-degree and folded-cell checks for the prescribed circle channel."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb,cos,exp,log,pi,sin,sqrt


def Laurent():
    cert=0
    a={0:1}
    for m in range(1,80):
        b=defaultdict(int)
        for k,c in a.items():
            b[k-1]-=c
            b[k]+=2*c
            b[k+1]-=c
        a=dict(b)
        assert set(a)==set(range(-m,m+1))
        for k in a:
            assert a[k]==(-1)**(abs(k))*comb(2*m,m+k)
            cert+=1
    return cert


def central_cells():
    checks=0
    for q in range(3,50,2):
        for j in range(11):
            base=F(j,11*q)-F(1,2*q)
            near=[]
            for r in range(q):
                x=base+F(r,q)
                x-=int(x+F(1,2)) if x>=0 else 0
                if -F(1,2*q)<=x<F(1,2*q):
                    near.append(x)
            assert near==[base]
            checks+=1
    return checks


def bounds():
    for q in range(3,1000,2):
        M=(q-1)//2
        assert F(4*M,128*q)<F(1,64)
        assert log(2)*(F(1,2)-F(q,2))<-q/128
        x=pi/q
        m=sin(x)/x
        assert m**3>cos(x)
    assert abs(sin(pi/3)/(pi/3)-3*sqrt(3)/(2*pi))<1e-15
    return 499


if __name__=="__main__":
    print("PASS exact Laurent support and folded-cell checks:",Laurent(),central_cells())
    print("PASS scalar threshold sanity:",bounds())
