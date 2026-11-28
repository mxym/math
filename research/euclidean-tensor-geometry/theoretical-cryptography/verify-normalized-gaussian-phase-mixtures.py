#!/usr/bin/env python3
"""Exact finite checks for normalized versus mass-reweighted phase averaging."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def cosine4(j): return (1,0,-1,0)[j%4]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def qtri(a,b): return a*a+a*b+b*b

norms=defaultdict(list)
for a,b in product(range(-9,10),repeat=2):
    qq=qtri(a,b)
    norms[qq].append((a,b))
    assert qq%2==(0 if (a%2,b%2)==(0,0) else 1)
    if (a%2,b%2)==(0,0): assert qq%4==0
assert set(norms[1])=={(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)}
assert set(norms[3])=={(1,1),(-1,-1),(2,-1),(-2,1),(1,-2),(-1,2)}
assert not norms[2]
assert {((x)%2,(y)%2) for x,y in norms[1]}=={(1,0),(0,1),(1,1)}
for x,y in product(range(-7,8),repeat=2):
    assert qtri(x,y)==qtri(y,x)==qtri(-x-y,y)
print('triangular parity, shells and isometry checks:',19**2,15**2)

def add(p,q): return tuple(a+b for a,b in zip(p,q))
def scale(r,p): return tuple(r*a for a in p)
def mul(p,q):
    a,b=p
    c,d=q
    return a*c+3*b*d,a*d+b*c
one=(F(1),F(0))
ca=(F(-1,2),F(1,2))
ca2=mul(ca,ca)
assert add(add(scale(2,ca),scale(2,ca2)),(-1,0))==(0,0)
y2=scale(4,mul(add(one,scale(-1,ca2)),mul(add(one,scale(-1,ca)),add(one,scale(-1,ca)))))
assert y2==(-9,6)
assert add(add(mul(y2,y2),scale(18,y2)),(-27,0))==(0,0)
print('sharp triangular endpoint over Q(sqrt(3)): PASS')

# Independent rational complex fixtures for the discriminant identity.
def cmul(p,q):
    a,b=p
    c,d=q
    return a*c-b*d,a*d+b*c
def conj(z): return (z[0],-z[1])
def sub(p,q): return add(p,scale(-1,q))
def triple(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
ccount=0
for t,w in product((F(0),F(1,2),F(-1,3),F(2),F(3,4),F(1)),repeat=2):
    z1,z2=triple(t),triple(w)
    z3=conj(cmul(z1,z2))
    delta=(F(1),F(0))
    for a,b in ((z1,z2),(z1,z3),(z2,z3)):
        u=sub(a,b)
        delta=cmul(delta,cmul(u,u))
    s=add(add(z1,z2),z3)
    r=dot(s,s)
    s3=cmul(cmul(s,s),s)[0]
    assert delta==(r*r+18*r-8*s3-27,0)
    assert delta[0]<=0
    ccount+=1
print('independent cubic discriminant fixtures:',ccount)

def mouter(v):
    return v[0]**2,v[0]*v[1],v[1]**2
def padd(a,b): return tuple(x+y for x,y in zip(a,b))
def trace(e): return e[0]+e[2]
cut=20
vec=[v for v in product(range(-4,5),repeat=2) if 0<trace(mouter(v))<=cut]
pr=[v for v in vec if gcd(abs(v[0]),abs(v[1]))==1 and 2*trace(mouter(v))<=cut]
rchecks=0
for v in pr:
    target=tuple(2*n for n in mouter(v))
    # Enumerate all possible first summands by PSD of the remaining matrix.
    first=[]
    for u in vec:
        a,b,c=tuple(x-y for x,y in zip(target,mouter(u)))
        if a>=0 and c>=0 and a*c>=b*b: first.append(u)
    assert set(first)=={v,tuple(-x for x in v)}
    rchecks+=len(vec)
print('rank-one doubled-exponent candidate checks:',len(pr),rchecks)

# One phase from each negation pair of the half-shift orbit.
phases=0
for d in range(1,6):
    orbit=[(1+2*e[0],)+tuple(2*x for x in e[1:]) for e in product((0,1),repeat=d)]
    pos=[t for t in orbit if t[0]==1]
    assert len(pos)==2**(d-1)
    assert set(pos)|{tuple((-x)%4 for x in t) for t in pos}==set(orbit)
    for v in product(range(-2,2),repeat=d):
        if any(x%2 for x in v):
            assert sum(cosine4(dot(v,t)) for t in pos)==0
            phases+=1
print('half-orbit exact cosine cancellations:',phases)

# Compatibility is a condition in the generated subgroup, not the ambient mod-2 span.
V=((1,0,0),(0,1,0),(1,1,2))
theta=(F(1,4),F(1,4),F(-1,8))
assert all(dot(v,theta)==F(1,4) for v in V)
assert tuple(sum(v[j] for v in V)%2 for j in range(3))==(0,0,0)
assert not any(all(dot(v,t)%4 in (1,3) for v in V) for t in product(range(4),repeat=3))
print('proper generated subgroup quarter-phase fixture: PASS')

checks=0
for phase in product(range(4),repeat=2):
    S=[sum(cosine4(dot(v,phase)) for v in norms[i]) for i in range(5)]
    A=[0,S[1],0,S[3],0]
    # Independent formal series division for A/S to degree four.
    quot=[]
    assert S[0]==1
    for i in range(5):
        quot.append(A[i]-sum(quot[i-j]*S[j] for j in range(1,i+1)))
    assert quot[:4]==[0,S[1],-S[1]**2,S[3]+S[1]**3]
    # Recover all tested coefficients from a finite Vandermonde system.
    xs=(F(1,2),F(1,4),F(1,8))
    ys=[sum(F(a)*x**i for i,a in enumerate(quot[:4]))/x for x in xs]
    d01=(ys[1]-ys[0])/(xs[1]-xs[0])
    d12=(ys[2]-ys[1])/(xs[2]-xs[1])
    a3=(d12-d01)/(xs[2]-xs[0])
    a2=d01-a3*(xs[0]+xs[1])
    a1=ys[0]-a2*xs[0]-a3*xs[0]**2
    assert [a1,a2,a3]==quot[1:4]
    checks+=1
print('triangular power-series and Vandermonde fixtures:',checks)
