#!/usr/bin/env python3
"""Exact finite replay for FactorBoundedAngleZeroModes.md."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, not with -O")

Z=(F(0),F(0))
ONE=(F(1),F(0))
I=(F(0),F(1))


def ga(a,b):
    return a[0]+b[0],a[1]+b[1]


def gm(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def ns(a):
    return a[0]*a[0]+a[1]*a[1]


def circle(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


def sign_root(a,b):
    """Sign of a+b sqrt(2), for rationals."""
    if a==0:
        return (b>0)-(b<0)
    if b==0 or (a>0)==(b>0):
        return (a>0)-(a<0)
    q=a*a-2*b*b
    return ((q>0)-(q<0))*(1 if a>0 else -1)


def zeta_d2(v):
    return (1+ns(v),-v[0]-v[1])


def le(a,b):
    return sign_root(a[0]-b[0],a[1]-b[1])<=0


def powers(u,q):
    z=ONE
    for _ in range(q):
        z=gm(z,u)
        yield z


def calibration_replay():
    rng=Random(28320261129)
    Q=25
    delta=F(1,8)
    h=delta/(16*Q)
    covered=0
    for k in range(-210,211):
        u=circle(F(k,61))
        near=list(map(zeta_d2,powers(u,Q)))
        if not any(le(x,((delta/2)**2,F(0))) for x in near):
            continue
        v=ga(u,(h*F(rng.randint(-3,3),4),h*F(rng.randint(-3,3),4)))
        best=None
        idx=None
        for m,y in enumerate(powers(v,Q)):
            d=zeta_d2(y)
            if best is None or not le(best,d):
                best,idx=d,m
        assert le(near[idx],(delta**2,F(0)))
        covered+=1
    assert covered>100
    # Dirichlet rational residue grid step, tested for all reduced residues
    # at small q and target 1/8.
    residue_tests=0
    from math import gcd
    for q in range(8,66):
        for a in range(1,q):
            if gcd(a,q)!=1:
                continue
            pts=[F((m*a)%q,q) for m in range(1,q)]
            assert min(abs(y-F(1,8)) for y in pts)<=F(1,2*q)
            residue_tests+=1
    return covered,residue_tests


def c_add(a,b):
    r=list(a)+[F(0)]*max(0,len(b)-len(a))
    for i,x in enumerate(b):
        r[i]+=x
    while r and not r[-1]:
        r.pop()
    return tuple(r)


def c_mul(a,b):
    t=()
    for j,x in enumerate(b):
        t=c_add(t,(F(0),)*j+tuple(y*x for y in a))
    return t


def ctl(state,a,b,t):
    out={}
    for k,p in state.items():
        if k>>a&1 and k>>b&1:
            out[k]=c_add(out.get(k,()),c_mul(p,(F(1,2),F(1,2))))
            kk=k^(1<<t)
            out[kk]=c_add(out.get(kk,()),c_mul(p,(F(1,2),F(-1,2))))
        else:
            out[k]=c_add(out.get(k,()),p)
    return {k:p for k,p in out.items() if p}


def truth(state,n,rule):
    # n controls occupy the bottom n bits; fresh output at n; only n=2,3 here.
    for pat in range(1<<n):
        if not (rule>>pat&1):
            continue
        invert=((1<<n)-1)^pat
        state={k^invert:p for k,p in state.items()}
        if n==2:
            state=ctl(state,0,1,n)
        else:
            helper=n+1+pat
            state=ctl(state,0,1,helper)
            state=ctl(state,helper,2,n)
        state={k^invert:p for k,p in state.items()}
    return state


def odds_poly(p):
    out={}
    for i,x in enumerate(p):
        for j,y in enumerate(p):
            out[i-j]=out.get(i-j,F(0))+x*y
    return {k:v for k,v in out.items() if v}


def dout(states,flag):
    p={}
    for a,amp in states.items():
        if a>>flag&1:
            for k,v in odds_poly(amp).items():
                p[k]=p.get(k,F(0))+v
    return {k:v for k,v in p.items() if v}


def dm(a,b):
    p={}
    for i,x in a.items():
        for j,y in b.items():
            p[i+j]=p.get(i+j,F(0))+x*y
    return {k:v for k,v in p.items() if v}


def detector_replay():
    s={0:F(1,2),1:F(-1,4),-1:F(-1,4)}
    ncases=0
    for n in (2,3):
        for rule in range(1<<(1<<n)):
            # Exact OR and AND, plus arbitrary truth-table specializations.
            if n==3 and rule%7 and rule not in (254,128):
                continue
            for x in range(1<<n):
                states=truth({x:(F(1),)},n,rule)
                assert all((a&((1<<n)-1))==x for a in states)
                got=dout(states,n)
                expect={} if not (rule>>x&1) else s if n==2 else dm(s,s)
                assert got==expect
                ncases+=1
    # One-sided recursive success bound, with exact single-gate
    # attenuations s for AND and s^2 for 3-input OR.
    atten=1-F(1,1000)
    q=F(1,16)
    assert (1-(1-(1-q)**2*atten)**3)*atten**2>=1-q
    for e in (F(1,128),F(1,256),F(1,1024),F(1,65536)):
        assert (2*e+e/4)**3+e/4<=e
    return ncases


def grid_and_parity():
    tests=0
    for a,b,c in product((0,1),repeat=3):
        assert 4*a*b*c == a+b+c-(a^b)-(a^c)-(b^c)+(a^b^c)
        tests+=1
    roots=(ONE,I,(-F(1),F(0)),(F(0),-F(1)))
    for k in range(-8,9):
        x=Z
        for j in range(4):
            x=ga(x,roots[(j*k)%4])
        assert x==((F(4),F(0)) if k%4==0 else Z)
        tests+=1
    return tests


if __name__=="__main__":
    a,r=calibration_replay()
    d=detector_replay()
    g=grid_and_parity()
    print("PASS",a,"exact calibration selections;",r,
          "Dirichlet residue rows;",d,"all-angle truth tables;",
          g,"Clifford parity/grid identities")
