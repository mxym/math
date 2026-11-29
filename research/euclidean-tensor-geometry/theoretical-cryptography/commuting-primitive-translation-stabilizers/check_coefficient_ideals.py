#!/usr/bin/env python3
"""Small exact coefficient-ideal Gröbner and imperfect-field coordinate checks."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations,product
from math import comb
import random

class Polys:
    def __init__(self,r,p):self.r=r;self.p=p;self.z=(0,)*r
    def clean(self,a):
        p=self.p
        return {e:(v%p if p else Fraction(v)) for e,v in a.items() if v and (not p or v%p)}
    def mon(self,i):return {tuple(int(j==i) for j in range(self.r)):1}
    def plus(self,a,b,c=1):
        z=defaultdict(int,a)
        for e,v in b.items():z[e]+=c*v
        return self.clean(z)
    def times(self,a,b):
        z=defaultdict(int)
        for e,v in a.items():
            for f,w in b.items():z[tuple(x+y for x,y in zip(e,f))]+=v*w
        return self.clean(z)
    def pow(self,a,e):
        z={self.z:1}
        for _ in range(e):z=self.times(z,a)
        return z
    def inv(self,c):return pow(c,-1,self.p) if self.p else 1/Fraction(c)
    def shift(self,q,e,c=1):
        return self.clean({tuple(x+y for x,y in zip(f,e)):c*v for f,v in q.items()})
    def rem(self,f,G):
        f=self.clean(f);r={}
        while f:
            e=max(f);c=f[e]
            for g in G:
                a=max(g); delta=tuple(x-y for x,y in zip(e,a))
                if min(delta)>=0:
                    f=self.plus(f,self.shift(g,delta,c*self.inv(g[a])),-1)
                    break
            else:r[e]=f.pop(e)
        return r
    def gb(self,F):
        G=[];pairs=[]
        def attach(f):
            f=self.rem(f,G)
            if f:
                pairs.extend((i,len(G)) for i in range(len(G)))
                G.append(self.shift(f,self.z,self.inv(f[max(f)])))
        for f in F:attach(f)
        while pairs:
            i,j=pairs.pop()
            a=max(G[i]);b=max(G[j])
            x=tuple(max(0,v-u) for u,v in zip(a,b))
            y=tuple(max(0,u-v) for u,v in zip(a,b))
            attach(self.plus(self.shift(G[i],x),self.shift(G[j],y),-1))
        keep=[]
        for i,g in enumerate(G):
            e=max(g)
            if any(all(a<=b for a,b in zip(max(h),e)) and (max(h)!=e or j<i)
                   for j,h in enumerate(G) if j!=i):continue
            keep.append(g)
        ans=[self.rem(g,keep[:i]+keep[i+1:]) for i,g in enumerate(keep)]
        assert all(not self.rem(f,ans) for f in F)
        return sorted(ans,key=max)
    def crosscoeff(self,P,Q):
        # Coefficients in t of P(t+a)Q(t)-Q(t+a)P(t).
        out=defaultdict(lambda:defaultdict(int))
        for A,B,sgn in ((P,Q,1),(Q,P,-1)):
            for e,c in A.items():
                for a in product(*(range(n+1) for n in e)):
                    t=sgn*c
                    for x,y in zip(e,a):t*=comb(x,y)
                    for f,w in B.items():
                        out[tuple(x-y+z for x,y,z in zip(e,a,f))][a]+=t*w
        return [self.clean(f) for f in out.values() if self.clean(f)]
    def addcoeff(self,Q):
        blocks=defaultdict(lambda:defaultdict(int))
        for e,c in Q.items():
            for a in product(*(range(n+1) for n in e)):
                if not any(a):continue
                t=c
                for x,y in zip(e,a):t*=comb(x,y)
                blocks[tuple(x-y for x,y in zip(e,a))][a]+=t
        return [self.clean(f) for f in blocks.values() if self.clean(f)]

def additive(G,p):
    for g in G:
        for e in g:
            ns=[x for x in e if x]
            if len(ns)!=1:return False
            k=ns[0]
            if p:
                while k%p==0:k//=p
            if k!=1:return False
    return True

R=random.Random(327)
explicit=random_checks=gens=0
for p in (0,2,3,5):
    A=Polys(3,p)
    x,y,z=(A.mon(i) for i in range(3))
    gap=A.plus(y,A.pow(x,p or 1),-1)
    Q=A.plus(A.times(gap,A.pow(z,p)),z) if p else A.plus(A.times(A.pow(gap,2),z),A.pow(z,5))
    assert A.gb(A.addcoeff(Q))==A.gb([gap,z])
    assert A.gb(A.addcoeff(A.pow(Q,p) if p else Q))==A.gb([A.pow(gap,p),A.pow(z,p)] if p else [gap,z])
    num=Q if p else A.plus(A.times(gap,z),A.pow(z,2))
    den=A.plus(A.pow(z,p or 1),{A.z:1})
    assert A.gb(A.crosscoeff(num,den))==A.gb([gap,z])
    explicit+=3
    if p:
        ar=A.plus(A.plus(A.pow(x,p),A.pow(y,p)),y,-1)
        assert A.gb(A.addcoeff(ar))==A.gb([ar])
        explicit+=1
    else:
        # A single nonlinear polynomial with a two-dimensional linear shift group.
        f=A.plus(A.plus(x,y),z,-2)
        assert A.gb(A.addcoeff(A.pow(f,4)))==A.gb([f])
        explicit+=1
    # A nonlinear linearized map composed with a random ordinary polynomial.
    for j in range(24):
        target=A.plus(A.plus(gap,x,R.randrange(-2,3)),z,R.randrange(-2,3))
        aux=A.plus(z,A.pow(y,p or 1),R.randrange(-2,3))
        Q={}
        for i in range(4):
            e,f=R.randrange(4),R.randrange(3)
            Q=A.plus(Q,A.times(A.pow(target,e),A.pow(aux,f)),R.randrange(-3,4))
        G=A.gb(A.addcoeff(Q))
        assert additive(G,p),(p,Q,G)
        gens+=len(G);random_checks+=1

# Pure polynomial arithmetic (no perfection) in F_p[s,x,y].
# The leading x,y trace powers use coefficients s of s-adic valuation one.
coords=0
for p in (2,3,5,7):
    A=Polys(3,p);s,x,y=(A.mon(i) for i in range(3))
    r1=A.plus(A.times(s,A.pow(x,p)),y)
    r2=A.plus(A.times(s,A.pow(x,p*p)),A.pow(y,p))
    g=A.plus(r1,A.times(s,A.pow(x,p)),-1)
    assert g==y
    assert not A.plus(A.plus(r2,A.times(s,A.pow(x,p*p)),-1),A.pow(g,p),-1)
    leads={(p**j,0) for j in range(4)}|{(0,p**j) for j in range(4)}
    assert len(leads)==8
    coords+=1
print("exact fixed coefficient ideals / varied additive Gröbner bases / basis generators:",explicit,random_checks,gens)
print("imperfect-field tower identities:",coords)
