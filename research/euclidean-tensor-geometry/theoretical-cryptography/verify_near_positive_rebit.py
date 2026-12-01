#!/usr/bin/env python3
"""Exact checks of the real near-positive circuit reduction, no dependencies."""
from fractions import Fraction as F
from itertools import combinations
from functools import reduce
from operator import xor


def dot(a,b):
    return (a&b).bit_count()%2


def functions(n):
    return [1<<i for i in range(n)]+[(1<<i)|(1<<j) for j in range(n) for i in range(j)]


def mask(n,x):
    return sum(1<<i for i,m in enumerate(functions(n)) if x&m==m)


def q(n,s,x):
    return dot(s,mask(n,x))


for n in (2,3,4):
    E=[mask(n,x) for x in range(1,1<<n)]
    for k in range(1,min(6,len(E))+1):
        assert all(reduce(xor,rs)!=0 for rs in combinations(E,k))
print("exact independence of up to six nonzero evaluation points")


def H(n,v):
    d=1<<n
    scale=1<<(n//2)
    assert scale*scale==d
    return [sum((-1 if dot(x,y) else 1)*v[y] for y in range(d))/scale for x in range(d)]


def flat(n,s,v):
    return H(n,[(-1 if q(n,s,x) else 1)*a for x,a in enumerate(v)])


def paw(a,b,v):
    return [(-1 if dot(b,x^a) else 1)*v[x^a] for x in range(len(v))]


def rot(a,b,v,c=F(3,5),d=F(4,5)):
    return [c*x+d*y for x,y in zip(v,paw(a,b,v))]


def flag2(v,a,b):
    """Flag-data amplitudes multiplied by sqrt(2), for rational arithmetic."""
    u=F(1,2)  # n=2 below
    return [a*u+b*x for x in v]+[a*u-b*x for x in v]


def square(v):
    return sum(a*a for a in v)


# Exhaustive exact moments and actual negative mass in a nontrivial n=4 case.
n=4
D=1<<n
psi=[F(1,4)]*D
alpha,beta=F(24,25),F(7,25)
N=1<<len(functions(n))
summed=[F(0)]*D
eta=F(0)
for s in range(N):
    v=flat(n,s,psi)
    assert sum(v)/4==psi[0]
    for i,t in enumerate(v):
        summed[i]+=t**6
        eta+=max(F(0),beta*abs(t)-alpha/4)**2/2
assert all(x/N<=F(15,D**3) for x in summed)
assert F(0)<eta/N<=15*beta**6/(2*alpha**4)
print("exact sixth moments, negative mass, and fixed reference amplitude")


n=2
D=1<<n
psi=[F(3,5),F(0),F(4,5),F(0)]
for s in range(1<<len(functions(n))):
    for a in range(1,D):
        for b in range(1,D):
            if not dot(a,b): continue
            pol=sum(1<<i for i in range(n) if q(n,s,a)^q(n,s,1<<i)^q(n,s,a^(1<<i)))
            aa,bb=b^pol,a
            flip=q(n,s,a)^dot(a,aa)
            sg=-1 if flip else 1
            v=flat(n,s,psi)
            assert flat(n,s,paw(a,b,psi))==[sg*u for u in paw(aa,bb,v)]
            rr=next(j for j in range(1,D) if not dot(aa,j))
            aff=[(dot(bb,x) | (dot(rr,x)<<1))^flip for x in range(D)]
            assert len(set(aff))==D
            phi=flag2(v,alpha,beta)
            pv=[F(0)]*(2*D)
            for t in range(2):
                for x,j in enumerate(aff):
                    pv[D*t+j]=phi[D*t+x]
            pos=[(pv[i]+pv[D+i])/2 for i in range(D)]
            sig=[(pv[i]-pv[D+i])/2 for i in range(D)]
            rs=rot(1,1,sig)
            updated=[p+r for p,r in zip(pos,rs)]+[p-r for p,r in zip(pos,rs)]
            final=[updated[D*t+j] for t in range(2) for j in aff]
            psi_new=rot(a,b,psi)
            assert final==flag2(flat(n,s,psi_new),alpha,beta)
            assert square(final)/2==1
            assert square(final[D:])/2==F(1,2)-alpha*beta*psi_new[0]
print("exact native transport, controlled rotation, and computational-basis flag")


# The normalized quadrant walk uses only (a+b*sqrt(2)) comparisons.
def sign(a,b):
    if a>=0 and b>=0: return int(bool(a or b))
    if a<=0 and b<=0: return -int(bool(a or b))
    z=a*a-2*b*b
    return (1 if z>0 else -1)*(1 if a>0 else -1)


for exponent in (4,5,7,10):
    b=F(1,1<<exponent)
    old,q0=0,1
    while q0<8/b:
        old,q0=q0,2*q0+old
    a,h=F(1,2),0
    found=False
    for j in range(q0):
        assert sign(a,h)>=0 and sign(a-1,h)<0
        if sign(a-F(1,2)+2*b,h)>=0 and sign(a-F(1,2)+b,h)<=0:
            found=True
            break
        a,h=a-1,h+1
        if sign(a-1,h)>=0: a-=1
    assert found and q0<=24/b
print("exact quadrant prep choices at several dyadic scales")


def positive(v):
    return [max(F(0),a) for a in v]


for au in range(-10,11):
    for vu in range(-10,11):
        a,v=F(au,7),F(vu,11)
        assert (max(a,0)-v)**2<=(a-v)**2+max(-v,0)**2
psi=z=[F(1),F(0),F(0),F(0)]
S=F(0)
for a,b in ((1,3),(2,2),(3,2),(1,1))*5:
    psi=rot(a,b,psi)
    z=positive(rot(a,b,z))
    S+=square(positive([-x for x in psi]))
    assert square([x-y for x,y in zip(psi,z)])<=S
    assert square(z)<=1
    assert (square(z[2:])-square(psi[2:]))**2<=4*S
print("exact accumulated squared clipping error and final probability bound")
