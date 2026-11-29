#!/usr/bin/env python3
"""Exact finite checks for FactorSparseHeisenbergTruncation.md."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def norm2(a):
    return sum(x*x for x in a)


def b2(a,b):
    return norm2(x-y for x,y in zip(a,b))


def top(a,K):
    I=set(sorted(range(len(a)),key=lambda i:(-abs(a[i]),i))[:K])
    return [v if j in I else F(0) for j,v in enumerate(a)]


def oversample():
    rng=Random(182)
    count=0
    for R,m in ((1,2),(1,4),(2,3),(4,5),(5,6)):
        K=R*(1+m*m)
        alpha=F(1,m)
        N=K+17
        for _ in range(47):
            x=[F(rng.randint(-8,8),rng.randrange(1,8)) for i in range(N)]
            supp=set(rng.sample(range(N),R))
            y=[F(rng.randint(-8,8)) if j in supp else F(0) for j in range(N)]
            u=[a+F(rng.randint(-7,7),32) for a in y]
            d2=b2(u,y)
            Kx=top(x,K)
            r=[a-b for a,b in zip(x,Kx)]
            # Actual top selection, including deterministic ties.
            f=b2(x,u)
            err=b2(Kx,u)
            assert err+norm2(r)==f+2*sum(a*b for a,b in zip(u,r))
            assert err+norm2(r)/2 <= (1+8*alpha)*f+10*d2
            count+=1
    return count


def htransform(x):
    y=list(x)
    step=1
    while step<len(y):
        for lo in range(0,len(y),step*2):
            for i in range(lo,lo+step):
                a,b=y[i],y[i+step]
                y[i],y[i+step]=a+b,a-b
        step*=2
    return [v/32 for v in y]


def trajectory():
    rng=Random(310)
    passes=0
    actual_drops=0
    T=3
    for _ in range(4):
        n=1024
        R=1
        K=R*(1+64*T*T)
        v=[F(1)]+[F(0)]*(n-1)
        a=list(v)
        D2=disc=F(0)
        for t in range(T):
            v=htransform(v)
            x=htransform(a)
            if t!=0:
                # Apply the same exact signed permutation before retaining.
                ix=list(range(n));rng.shuffle(ix)
                s=[rng.choice((-1,1)) for i in ix]
                v=[sg*v[i] for sg,i in zip(s,ix)]
                x=[sg*x[i] for sg,i in zip(s,ix)]
            y=top(v,R)
            a=top(x,K)
            d=b2(v,y)
            h=b2(a,x)
            D2+=d
            disc+=h
            assert norm2(v)==1
            assert disc<=60*D2 and b2(a,v)+disc/2<=30*D2
            passes+=1
            actual_drops+=int(h>0)
    return passes,actual_drops


def pauli_gates():
    def evolve(old,pos):
        a=(-7,24)
        new={}
        for s,w in old.items():
            for v in range(4):
                p=v.bit_count()
                c=F((a[0]**(2-p))*(a[1]**p),625)
                u=s^(v<<(2*pos))
                assert u not in new
                new[u]=w*c
        return new
    N=0
    counts=0
    for T,R in ((6,1),(7,2)):
        K=R*(1+64*T*T)
        true={0:F(1)}
        q={0:F(1)}
        D2=T2=F(0)
        for j in range(T):
            true=evolve(true,j)
            new=evolve(q,j)
            # Label bit zero means Z, one means Y; distinct blocks have
            # disjoint active sites, so supports aggregate without collision.
            I=set(sorted(new,key=lambda s:(-abs(new[s]),s))[:K])
            rs={s:w for s,w in new.items() if s not in I}
            q={s:new[s] for s in I}
            assert len(rs)<=16*K
            T2+=norm2(rs.values())
            U=sorted(map(abs,true.values()),reverse=True)
            D2+=norm2(U[R:])
            assert T2<=60*D2
            assert norm2(true.values())==1
            assert sum(abs(w) for w in rs.values())**2<=len(rs)*norm2(rs.values())
            counts+=int(bool(rs))
            N+=len(true)
    return N,counts


if __name__ == "__main__":
    print("EXACT sparse oversampling steps",oversample())
    print("EXACT orthogonal proxy steps/nonzero truncations",*trajectory())
    print("EXACT true Pauli entries/nonzero truncations",*pauli_gates())
    print("PASS")
