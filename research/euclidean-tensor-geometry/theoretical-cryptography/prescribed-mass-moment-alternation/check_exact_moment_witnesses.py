#!/usr/bin/env python3
"""Exact rational moment witnesses, transport profiles and projections."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from random import Random

def moments(x,a,d):
    return tuple(sum(w*t**j for t,w in zip(x,a)) for j in range(d+1))

def cdf_transport(x,a):
    order=sorted(zip(x,a))
    pref=0; out=0
    for (t,w),(u,_) in zip(order,order[1:]):
        pref+=w
        out+=abs(pref)*(u-t)
    return out

def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def integral(P,a,b):
    return sum(x*(b**(i+1)-a**(i+1))/(i+1) for i,x in enumerate(P))

witness=scale=signchecks=0
for k in range(1,9):
    for g in (lambda x:x,lambda x:x*x,lambda x:2*x*x-1):
        xs=tuple(Q(y) for y in sorted({s*g(i) for s in (-1,1) for i in range(1,k+1)}))
        N=2*k; assert len(xs)==N
        ww=tuple(1/prod(t-y for y in xs if y!=t) for t in xs)
        pos=sum(w for w in ww if w>0)
        ww=tuple(w/pos for w in ww)
        assert sorted(w for w in ww if w>0)==sorted(-w for w in ww if w<0)
        assert moments(xs,ww,N-1)==(0,)*(N-1)+(Q(1)/pos,)
        P=[Q(1)]
        for t in xs[1:-1]:
            P=mul(P,[-t,1])
        h=0; c=Q(0)
        for i in range(N-1):
            h+=ww[i]
            j=integral(P,xs[i],xs[i+1])
            assert h*j!=0
            c+=h*j
        assert abs(c)==sum(abs(sum(ww[:i+1])*integral(P,xs[i],xs[i+1])) for i in range(N-1))
        signchecks+=N-1
        D=cdf_transport(xs,ww)
        for t in (Q(1,19),Q(2,115),Q(1,795)):
            z=[Q(1,3)+t*x for x in xs]
            assert cdf_transport(z,ww)==t*D
            assert moments(z,ww,N-1)==(0,)*(N-1)+(t**(N-1)/pos,)
            scale+=1
        witness+=1

# Explicit collision for the same two-mass roster.
xs=(Q(0),Q(1,4),Q(3,4),Q(1))
a=(Q(1,3),-Q(2,3),Q(2,3),-Q(1,3))
assert moments(xs,a,3)==(0,0,0,-Q(1,16))
assert cdf_transport(xs,a)==Q(1,3)
ref=0
for a,b,t in ((Q(1,3),Q(2,3),Q(1,9)),(Q(1,5),Q(1,2),Q(1,11)),(Q(2,5),Q(3,5),Q(1,300))):
    x=(b*t,-a*t,Q(0))
    m=(a,b,-a-b)
    assert moments(x,m,2)==(0,0,a*b*(a+b)*t*t)
    assert cdf_transport(x,m)==2*a*b*t
    ref+=1

rng=Random(919)
dirs=0
for d in range(1,6):
    for n in range(2,10):
        for _ in range(5):
            pts=list({tuple(rng.randrange(-3,4) for i in range(d)) for _ in range(n)})
            dif=[tuple(x-y for x,y in zip(a,b)) for a,b in combinations(pts,2)]
            lim=1+(d-1)*len(dif)
            hits=[l for l in range(1,lim+1) if all(sum(a*l**i for i,a in enumerate(v)) for v in dif)]
            assert hits
            dirs+=1
print(f"Exact arbitrary-scale witnesses / affine scalings / sign-polynomial cells / reference splits / direction panels: {witness} / {scale} / {signchecks} / {ref} / {dirs}")
