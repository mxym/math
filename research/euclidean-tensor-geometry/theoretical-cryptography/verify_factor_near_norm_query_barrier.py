#!/usr/bin/env python3
"""Exact replay for FactorNearNormQueryBarrier.md."""
from fractions import Fraction as F
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, without -O")


def cp(a,b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def base(pairs):
    n=len(pairs)
    alpha=prod(a for a,b in pairs)
    beta=[]
    pref=F(1)
    for i,(u,v) in enumerate(pairs):
        z=(pref*v,F(0))
        for j in range(i+1,n):
            z=cp(z,pairs[j])
        assert i+1<n or z[1]==0
        if i+1<n:
            beta.extend(z)
        else:
            beta.append(z[0])
        pref*=u
    return alpha,tuple(beta),F(0)


def take(pairs,S):
    # In (u,v) variables alpha_S=2^-n sum_x prod_i(u_i+(-1)^x_i v_i).
    out=F(0)
    for x in S:
        out += prod(u-v if x>>i&1 else u+v for i,(u,v) in enumerate(pairs))
    return out/(1<<len(pairs))


def modded(pairs,S):
    a,b,_=base(pairs)
    z=take(pairs,S)
    return z,b,a-z


def norm_sq(v):
    a,b,z=v
    return a*a+sum(x*x for x in b)+z*z


def example_circle(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


def evaluate():
    rng=Random(27720261129)
    qchecked=anglechecked=targetchecked=0
    for n in range(1,15):
        N=1<<n
        for _ in range(12):
            eps=rng.choice((F(1,4),F(1,5),F(1,8),F(1,16)))
            cap=int(eps**2*N)
            q=rng.randint(0,cap)
            S=frozenset(rng.sample(range(N),q))
            s=F(q,N)
            assert s<=eps**2
            for _ in range(4):
                v=tuple(example_circle(F(rng.randint(-8,8),rng.randint(1,9)))
                        for _ in range(n))
                a=base(v)
                b=modded(v,S)
                assert norm_sq(a)==1
                change=norm_sq(b)-1
                assert change == -2*b[0]*b[2]
                assert change**2<=s*(1-s)<=eps**2
                anglechecked+=1

            # At a Boolean point choose u=1, v=+/-1 instead of 2^-1/2
            # times those numbers; the common homogeneous scale cancels.
            for x in S if n<=8 else rng.sample(tuple(S),min(24,q)):
                v=tuple((F(1),F(-1) if x>>i&1 else F(1)) for i in range(n))
                assert modded(v,S)==base(v)
                qchecked+=1
            target=((F(1),F(0)),)*n
            a,b=base(target),modded(target,S)
            assert a[0]==1 and not any(a[1]) and a[2]==0
            assert b[0]==s and b[2]==1-s and not any(b[1])
            assert b[0]**2/norm_sq(b)<F(1,3)
            targetchecked+=1

    print("PASS",anglechecked,"independent input norms;",qchecked,
          "queried basis coincidences;",targetchecked,"exact gap pairs")


if __name__=="__main__":
    evaluate()
