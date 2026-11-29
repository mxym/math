#!/usr/bin/env python3
"""Finite synthetic collision normalization and scalar integral checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

import mpmath as mp

rng=Random(82651277)


def fixture(q,n,sel):
    R=list(product(range(q),repeat=n))
    def mul(a,b):
        return tuple(sum(a[i]*b[(j-i)%n]*(1 if i<=j else -1)
                         for i in range(n))%q for j in range(n))
    def dif(a,b):
        return tuple((c-d)%q for c,d in zip(a,b))
    m=len(sel)
    ell=max(i for i,j in sel)+1
    E=list(product(range(q),repeat=m))
    D=[{s:w for s,w in enumerate(rng.choices(range(1,12),k=q))}
       for j in range(n)]
    T=[[rng.randrange(1,12) for h in range(q)] for j in range(m)]
    def w_s(x):
        a=1
        for i,j in enumerate(x): a*=D[i][j]
        return a
    def w_e(x):
        a=1
        for i,j in enumerate(x): a*=T[i][j]
        return a
    W={v:w_s(v) for v in R}; ws=sum(W.values())
    V={v:w_e(v) for v in E}; ve=sum(V.values())
    I={v:frozenset(mul(v,a) for a in R) for v in R}
    # Compute ideal occurrence both by differences and by cumulative weights.
    sub=sorted(set(I.values()),key=len)
    direct=defaultdict(int)
    pr=defaultdict(int)
    for x,y in product(R,repeat=2):
        v=dif(x,y)
        direct[I[v]]+=W[x]*W[y]
        for J in sub:
            if v in J:
                pr[J]+=W[x]*W[y]
    atom={}
    for J in sub:
        atom[J]=pr[J]-sum(v for K,v in atom.items() if K<J)
    assert atom==dict(direct)
    d=[]
    for j in range(m):
        st=sum(T[j])
        d.append([F(sum(T[j][x]*T[j][(x+a)%q] for x in range(q)),st*st)
                  for a in range(q)])
    def proj(v):
        return tuple(v[i][j] for i,j in sel)
    rhs=F(0)
    for J,a in atom.items():
        subim={proj(v) for v in product(J,repeat=ell)}
        S=F(0)
        for z in subim:
            b=F(1)
            for i,k in enumerate(z): b*=d[i][k]
            S+=b
        rhs+=F(q**m*a,len(subim)*ws*ws)*S
    total=0
    for A in product(R,repeat=ell):
        obs=defaultdict(int)
        for x,a in W.items():
            c=proj([mul(u,x) for u in A])
            for e,b in V.items():
                y=tuple((v+w)%q for v,w in zip(c,e))
                obs[y]+=a*b
        total+=sum(c*c for c in obs.values())
    lhs=F(q**m*total,ws*ws*ve*ve*len(R)**ell)
    assert lhs==rhs>=1
    return len(R)**ell,len(atom)


def f(s,z):
    # Narrow scaling uses a Poisson sum centered on the nearest period.
    z=z-mp.floor(mp.re(z)+mp.mpf(".5"))
    if s>1:
        return mp.jtheta(3,mp.pi*z,mp.exp(-s))
    return mp.sqrt(mp.pi/s)*sum(mp.exp(-mp.pi**2*(z+j)**2/s)
                               for j in range(-5,6))


def test_weights():
    count=0
    for q in (3,4,5):
        for s in map(mp.mpf,(".08",".4","1.2","5.3")):
            t=s/(q*q)
            for v in (-s/100,mp.mpf(0),s/100):
                if s>=1 and abs(v)>mp.mpf(".01"): continue
                for x in map(mp.mpf,(".02",".17",".499",".77")):
                    assert abs(f(s,x+1j*v))>mp.mpf(".8")*mp.re(f(s,x))
                    count+=1
            # Shared-phase collision and Haar semigroup quadratures.
            width=96
            grid=mp.mpf(0)
            haar=mp.mpf(0)
            for b in range(width):
                u=mp.mpf(b)/width
                fs=[mp.re(f(t,(u+j)/q)) for j in range(q)]
                den=mp.re(f(s,u))
                ha=[sum(fs[j]*fs[(j+k)%q] for j in range(q))/q**2
                    for k in range(q)]
                grid+=sum(ha)/den/width
                haar+=ha[1]/width
            assert abs(haar-f(2*t,mp.mpf(1)/q)/q)<mp.mpf("1e-26")
            assert abs(grid-1)<mp.mpf("1e-26")
            count+=2
    return count


if __name__=="__main__":
    mp.mp.dps=35
    c=[fixture(*z) for z in
       [(3,1,[(0,0),(1,0)]),(9,1,[(0,0),(1,0)]),
        (3,2,[(0,0),(1,1)]),(5,2,[(0,1),(1,0)])]]
    print("PASS designs / ideal weights =",*(sum(p) for p in zip(*c)),
          "; scalar checks =",test_weights())
