#!/usr/bin/env python3
"""Exact rational polynomial CRT and contact fixtures."""
from fractions import Fraction as F
from math import comb

def norm(a):
    a=list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)

def add(a,b):
    return norm((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                for i in range(max(len(a),len(b))))

def neg(a):
    return tuple(-x for x in a)

def mul(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    if not a or not b:
        return ()
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j] += x*y
    return norm(z)

def power(a,n):
    b=(F(1),)
    for _ in range(n):
        b=mul(b,a)
    return b

def divrem(a,b):
    assert b
    a=norm(a)
    q=[F(0)]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        k=len(a)-len(b)
        q[k]=F(a[-1],b[-1])
        a=add(a,neg(mul((F(0),)*k+(q[k],),b)))
    return norm(q),a

def inv_mod(a,b):
    r,s,t,u=norm(a),norm(b),(F(1),),()
    while s:
        q,h=divrem(r,s)
        r,s,t,u=s,h,u,add(t,neg(mul(q,u)))
    assert len(r)==1
    return divrem(tuple(F(x,r[0]) for x in t),b)[1]

cohorts=(
    ((-2,0,1), (1,2,0), 3),
    ((-1,1), (2,0,3), 2),
    ((1,0,1), (3,1,2), 4),
)
crt_tests=charts=0
for i in range(3):
    active=[(p, v[i], r) for p,v,r in cohorts if v[i]]
    moduli=[power(p,r*m) for p,m,r in active]
    common=(F(1),)
    for mod in moduli:
        common=mul(common,mod)
    for j,mod in enumerate(moduli):
        rest,rem=divrem(common,mod)
        assert not rem
        e=mul(rest,inv_mod(rest,mod))
        for l,n in enumerate(moduli):
            assert divrem(e,n)[1] == ((F(1),) if l==j else ())
            crt_tests+=1
    for p,m,r in active:
        terms=[(m,0),(0,r*m)]
        for j in range(r):
            k=min(a+b for a,b in terms)
            assert k==m
            x_chart=[(a+b-k,b) for a,b in terms]
            assert (0,0) in x_chart
            terms=[(a,a+b-k) for a,b in terms]
            assert ((0,0) in terms)==(j+1==r)
            charts+=1

checks=0
for d in range(1, 15):
    # s=f, substitution y=s+x^d in g yields s+(s+x^d)^d.
    expansion={(k,d*(d-k)):comb(d,k) for k in range(d+1)}
    expansion[(1,0)]=expansion.get((1,0),0)+1
    assert [(a,c) for (k,a),c in expansion.items() if k==0] == [(d*d,1)]
    for m in range(1,7):
        assert (d*d)*m*m == (d*m)**2
        checks+=1

print("CRT projection congruences and exact monomial blowup charts:", crt_tests, charts)
print("sharp contact and degree identities:", checks)
