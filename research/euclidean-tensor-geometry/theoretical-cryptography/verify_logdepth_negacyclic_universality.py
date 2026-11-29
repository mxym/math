#!/usr/bin/env python3
"""Standalone finite transfer checks for the log-depth universality argument."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, sin, sqrt, pi, prod
from random import Random

R=Random(610437)

def gram_frames():
    checks=0
    for d in (4,6,8,10,16,24,32,64):
        N=d//2
        for r in (1,2,3):
            ts=list(combinations(range(N),r))
            for J in (ts if len(ts)<64 else R.sample(ts,64)):
                cols=[]
                for j in J:
                    t=(2*j+1)*pi/d
                    cols.append([sqrt(2/d)*cos(t*i) for i in range(d)])
                    cols.append([sqrt(2/d)*sin(t*i) for i in range(d)])
                for a in range(2*r):
                    for b in range(2*r):
                        assert abs(sum(x*y for x,y in zip(cols[a],cols[b]))-(a==b))<3e-13
                        checks+=1
                for i in range(d):
                    assert abs(sum(x[i]**2 for x in cols)-2*r/d)<1e-14
                    checks+=1
    return checks

def telescoping():
    exact=power=0
    for L in (1,2,3,8,15):
        for _ in range(140):
            a=[F(R.randrange(20),R.randrange(1,11)) for _ in range(L)]
            b=[F(R.randrange(20),R.randrange(1,11)) for _ in range(L)]
            T=[(a[i]-b[i])*prod(a[:i])*prod(b[i+1:]) for i in range(L)]
            z=prod(a)-prod(b)
            assert sum(T)==z and abs(z)<=sum(map(abs,T))
            exact+=1
            for p in (0.125,0.25,0.5,0.8,0.975):
                lhs=float(abs(z))**p
                rhs=sum(float(abs(t))**p for t in T)
                assert lhs <= rhs+1e-11*max(1,rhs)
                power+=1
    return exact,power

def event(data,j,eta):
    if j is None:
        return True
    return data[j]>eta

def exact_joint_lookup(fn, inds,delta,less):
    values,mass=less
    total=0
    for indices in product(range(len(values)),repeat=len(inds)):
        arg=tuple(values[i] for i in indices)
        w=(1-delta)*prod(mass[i] for i in indices)
        if len(set(indices))==1:
            w+=delta*mass[indices[0]]
        total+=w*fn(dict(zip(inds,arg)))
    return total

def small_jump_transfer():
    nchecks=nrows=0
    for n in range(2,7):
        fs=(F(0),F(1,12),F(3,8),F(2,3))
        ps=(F(1,5),F(2,5),F(1,4),F(3,20))
        assert sum(ps)==1
        eta=F(1,4)
        weights=[F(R.randrange(-7,10),7) for _ in range(n)]
        small=lambda x:x if x<=eta else 0
        M=sum(weights)*sum(small(x)*p for x,p in zip(fs,ps))
        for delta in (F(0),F(1,50),F(1,100)):
            for j in [None]+list(range(n)):
                K=[l for l in range(n) if l!=j]
                check=lambda f,J:exact_joint_lookup(
                    lambda data:f(data)*event(data,j,eta),
                    tuple(set(J+([j] if j is not None else []))),
                    delta,(fs,ps)) if J or j is not None else f({})
                # Expand the first two moments using at most three sites per call.
                out=M*M*check(lambda _:1, [])
                for l in K:
                    out-=2*M*weights[l]*check(lambda x:small(x[l]),[l])
                    for t in K:
                        out+=weights[l]*weights[t]*check(
                             lambda x:small(x[l])*small(x[t]),[l,t])
                direct=0
                for inds in product(range(len(fs)),repeat=n):
                    xs=[fs[i] for i in inds]
                    if not event(xs,j,eta):
                        continue
                    pp=(1-delta)*prod(ps[i] for i in inds)
                    if len(set(inds))==1:
                        pp+=delta*ps[inds[0]]
                    direct+=pp*(sum(weights[l]*small(xs[l]) for l in K)-M)**2
                    nrows+=1
                assert out==direct and out>=0
                nchecks+=1
    return nchecks,nrows

if __name__=="__main__":
    print("PASS odd-root frame identities:",gram_frames())
    print("PASS exact product telescopes / fractional powers:",*telescoping())
    print("PASS conditioned moment expansions / rows:",*small_jump_transfer())
