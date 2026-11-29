#!/usr/bin/env python3
"""Exact support, Fourier, and first-variation checks at the flat baseline."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise SystemExit("Run without -O.")


C0=(F(0),F(0))
C1=(F(1),F(0))
CI=(F(0),F(1))
Q0=(F(0),)*4
Q1=(F(1),F(0),F(0),F(0))
QI=(F(0),F(1),F(0),F(0))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(q,s):
    return tuple(a*s for a in q)


def cmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def conj(a):
    return a[0],-a[1]


def qm(a,b):
    w,x,y,z=a
    W,X,Y,Z=b
    return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)


def lat(a,b,n):
    return tuple(((a>>i)&1)-((b>>i)&1) for i in range(n))


def lexpair(support):
    P=[(a,b) for a,b in combinations(support,2) if a&b not in (a,b)]
    if not P:
        return None
    return max(P,key=lambda p:(p[0]^p[1]).bit_count())


def mixed(exponent):
    return 1 in exponent and -1 in exponent


def Fourier(Q,n):
    out=defaultdict(lambda:C0)
    for a,u in Q.items():
        for b,v in Q.items():
            key=lat(a,b,n)
            out[key]=add(out[key],cmul(u,conj(v)))
    return out


def support_checks():
    rng=Random(78352184)
    cnt=0
    for n in range(1,6):
        crs=range(1<<n)
        at=range(1<<(1<<n)) if n<=3 else [rng.randrange(1<<(1<<n)) for _ in range(2000)]
        for w in at:
            support=[k for k in crs if w>>k&1]
            chosen=lexpair(support)
            Q={k:(F(rng.randrange(1,4)),F(rng.randrange(-2,3))) for k in support}
            if chosen:
                a,b=chosen
                e=lat(a,b,n)
                bitplus=a&~b
                bitminus=b&~a
                assert not any((x,y)!=(a,b) and x&~y==bitplus and y&~x==bitminus
                               for x in support for y in support)
                assert mixed(e)
                coeff=cmul(Q[a],conj(Q[b]))
                assert coeff!=C0
                # Check the full Fourier sum for the extremal coefficient only.
                raw=(F(0),F(0))
                for x in support:
                    for y in support:
                        if x&~y==bitplus and y&~x==bitminus:
                            raw=add(raw,cmul(Q[x],conj(Q[y])))
                assert raw==coeff
            else:
                assert all(not mixed(z) for z in Fourier(Q,n))
            cnt+=1
    out=Fourier({1:(F(1,2),F(0)),2:(F(1,2),F(0))},2)
    assert out[(1,-1)]==(F(1,4),F(0))
    print("chain mixed-support checks:",cnt)


def product_c(v):
    p=C1
    for z in v:
        p=cmul(p,z)
    return p


def eval_poly(Q,z):
    b=C0
    for k,c in Q.items():
        p=product_c(z[i] for i in range(len(z)) if k>>i&1)
        b=add(b,cmul(c,p))
    return b


def exact_underlying(s,t):
    v=(s, t)
    assert s*s+t*t==1
    return v


def directions():
    rng=Random(6220128)
    vals=[(F(1),F(0)),(F(3,5),F(4,5)),(F(5,13),F(-12,13)),
          (F(8,17),F(15,17))]
    num=0
    for n in range(1,13):
        for _ in range(60):
            pairs=[exact_underlying(*rng.choice(vals)) for j in range(n)]
            z=[cmul(conj(v),conj(v)) for v in pairs]
            c=[(F(rng.randrange(-5,6),13),F(rng.randrange(-4,5),11))
               for j in range(n+1)]
            x=[C0]*n
            t=c[n]
            for j in reversed(range(n)):
                x[j]=t
                t=add(t,c[j])
            h0=t
            h=[scale(cmul(CI,v),2) for v in x]
            base=Q1
            D=(F(0),F(0),*h0)
            for (a,b),(p,q) in zip(pairs,h):
                first=(a,b,F(0),F(0))
                second=(F(0),F(0),b*p,b*q)
                D=add(qm(D,first),qm(base,second))
                base=qm(base,first)
            new=qm((base[0],-base[1],F(0),F(0)),D)
            ss=[sum(1<<i for i in range(j,n)) for j in range(n+1)]
            target=eval_poly(dict(zip(ss,c)),z)
            assert new[:2]==C0 and new[2:]==target
            Q=dict(zip(ss,c))
            Freq=Fourier(Q,n)
            assert all(not mixed(k) or not any(v) for k,v in Freq.items())
            P2={}
            for k,v in Freq.items():
                if min(k)>=0:
                    mask=sum(bit<<i for i,bit in enumerate(k))
                    P2[mask]=scale(v,-1 if mask else F(-1,2))
            p2=eval_poly(P2,z)
            s=F(1,20)
            f=add(C1,scale(p2,s*s))
            q=scale(target,s)
            norm=sum(a*a for a in f+q)
            assert norm-1==s**4*sum(t*t for t in p2)
            num+=1
    print("exact word tangents and quartic completions:",num)


if __name__=="__main__":
    support_checks()
    directions()
    print("PASS")
