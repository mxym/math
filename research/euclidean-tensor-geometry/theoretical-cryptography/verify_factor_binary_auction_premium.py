#!/usr/bin/env python3
"""Exact arithmetic checks for rectangle-auction menu lists and sharp witness."""
from fractions import Fraction as F
from itertools import product


def require(x, text):
    if not x:
        raise RuntimeError(text)


def pay(a,b,t,A,B,e,f,g,c,d):
    return (a*A/t+b*B,a+t+b*d-e,b+1+a*c-f,a+b+t+1-g)


def six(a,b,t):
    A=a+b
    return [(0,a+t,b+1,A+t+1),
            (0,a+t,A+1,A+1),
            (0,A+t,A+t,A+t),
            (b,A+t,b,A+t),
            (a,a,A+1,A+1),
            (A,A,A,A)]


def four(a,b,t):
    A=a+b; w=1-t
    return [(0,a+t+b*t,A+1,A+1),
            (b*t,a+t+b*t,b+w,A+1),
            (b*w,A+t,A+t,A+t),
            (a+b*w,a+b*w,A+t,A+t)]


def verify_menu_samples():
    for a,b,t in product([F(0),F(1,4),F(1),F(2)],
                         [F(0),F(1,2),F(1),F(4)],
                         [F(1,6),F(3,7),F(2,3),F(1)]):
        d=six(a,b,t); r=four(a,b,t)
        for aa,bb,cc,dd in product([0,1],repeat=4):
            A=t*aa; B=bb
            g=max(A+B,A+dd,B+t*cc)
            e=max(A,g-1);f=max(B,g-t)
            p=pay(a,b,t,A,B,e,f,g,cc,dd)
            require(any(all(x<=y for x,y in zip(p,q)) for q in d),
                    "one of all 16 deterministic assignment rows")
        roots=[0,t,1,t+1]
        for g in roots:
            A0=max(0,g-1);B0=max(0,g-t);R=g-A0-B0
            for A,B in [(A0,B0),(A0+R,B0),(A0,B0+R)]:
                c=(g-B)/t; d1=g-A
                require(pay(a,b,t,A,B,A,B,g,c,d1) in d+r,
                        "one of 12 canonical endpoint menus")
        require(tuple((1-t)*x+t*y for x,y in zip(d[0],d[3]))==r[1],
                "first exact convex combination")
        require(tuple(t*x+(1-t)*y for x,y in zip(d[4],d[5]))==r[3],
                "second exact convex combination")


def root(t):
    return t*t*t-3*t+1


def ratio_from_root(t):
    return 1+t/(3-2*t)


def witness(z):
    w=1/(2-z);t=(1-z)*w;a=z*w;b=(1-2*z)*w/z
    return a,b,t,(z,z,1-2*z,F(0))


def sum_pay(p,m):
    return sum(x*y for x,y in zip(p,m))


verify_menu_samples()
l=F(347296355333,10**12);u=F(347296355334,10**12)
require(F(1,3)<l<u<F(2,5) and root(l)>0>root(u),"unique witness root bounds")
require(F(1150644251,10**9)<ratio_from_root(l)<ratio_from_root(u)
        <F(1150644252,10**9),"sharp-ratio decimal isolator")
a,b,t,p=witness(F(347296355333,10**12))
d=[sum_pay(p,m) for m in six(a,b,t)]
r=[sum_pay(p,m) for m in four(a,b,t)]
require(d[1]==d[2]==d[3]==d[5]>max(d[0],d[4]),"four tied exact deterministic supports")
require(r[2]/d[2]>F(1150644251,10**9), "fixed rational witness nearly sharp")
# Direct algebraic identity used to simplify the exact witness ratio.
for z in [F(0),F(1,3),F(2,5),F(1),F(2)]:
    require((1-2*z)*(3-2*z)-(2-z)*(1-z)**2==root(z),"cubic relation")
print("PASS")
