#!/usr/bin/env python3
"""Synthetic interval integration and log-Lipschitz tree verification."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import floor,ceil
from random import Random

import mpmath as mp

rng=Random(526247)


def rat(x):
    return mp.mpf(x.numerator)/x.denominator


def lse(zs):
    zs=list(zs)
    a=max(zs)
    return a+mp.log(sum(mp.exp(x-a) for x in zs))


@lru_cache(maxsize=None)
def scalar(t,z):
    d=rat(abs(z-round(z)))
    if t>1:
        return mp.log(mp.jtheta(3,mp.pi*d,mp.exp(-rat(t))))
    b=mp.pi**2/rat(t)
    return mp.log(mp.pi/rat(t))/2-b*d*d+mp.log(
        sum(mp.exp(-b*(j*j+2*j*d)) for j in range(-12,13)))


def arg(q,fa,x):
    t,c,s=fa
    return c+F(s*x,q)


def logproduct(q,Fx,x):
    return sum(scalar(t,arg(q,(t,c,s),x)) for t,c,s in Fx)


def first(lo,hi,pred):
    a,b=lo-1,hi+1
    while b-a>1:
        m=(a+b)//2
        if pred(m):b=m
        else:a=m
    return b


def pieces(q,Fx,a,b):
    cuts={a,b+1}
    for t,c,s in Fx:
        mm,MM=sorted((arg(q,(t,c,s),a),arg(q,(t,c,s),b)))
        for d in range(ceil(2*mm),floor(2*MM)+1):
            root=q*(F(d,2)-c)/s
            for k in (floor(root),floor(root)+1):
                if a<k<=b:cuts.add(k)
    ls=sorted(cuts)
    return list(zip(ls,[x-1 for x in ls[1:]]))


def interval(q,Fx,a,b):
    logs=[]
    h=F(1,181)
    B=30+4*len(Fx)+q.bit_length()
    for l,r in pieces(q,Fx,a,b):
        z0=tuple(round(arg(q,fa,l)) for fa in Fx)
        def Q(z):
            return sum((arg(q,fa,z)-j)**2/fa[0]
                       for fa,j in zip(Fx,z0) if fa[0]<=1)
        ks=tuple((t,c-j,F(s,q)) for (t,c,s),j in zip(Fx,z0) if t<=1)
        aa=sum(s*s/t for t,c,s in ks)
        bb=sum(c*s/t for t,c,s in ks)
        m=max(l,min(r,round(-bb/aa))) if aa else l
        m0=Q(m)
        lo=first(l,m,lambda z:Q(z)-m0<=B)
        hi=first(m,r,lambda z:Q(z)-m0>B)-1
        assert lo<=m<=hi
        cuts={lo,hi+1}
        for p,P,flip in [(lo,m,True),(m+1,hi,False)]:
            if P<p:continue
            val=lambda j:Q(p+P-j if flip else j)-m0
            for j in range(floor(val(p)/h),floor(val(P)/h)+2):
                cut=first(p,P,lambda w:val(w)>=j*h)
                k=p+P+1-cut if flip else cut
                if lo<=k<=hi+1:cuts.add(k)
        for fa,j in zip(Fx,z0):
            t,c,s=fa
            @lru_cache(maxsize=None)
            def adj(z):
                y=arg(q,fa,z)
                if t>1:return scalar(t,y)
                e=rat(abs(y-j))
                u=mp.pi**2/rat(t)
                return mp.log(sum(mp.exp(-u*(k*k+2*k*e)) for k in range(-12,13)))
            flip=adj(lo)>adj(hi)
            val=lambda j:adj(lo+hi-j if flip else j)
            for i in range(int(mp.floor(val(lo)/rat(h))),int(mp.floor(val(hi)/rat(h)))+2):
                cut=first(lo,hi,lambda x:val(x)>=i*rat(h))
                k=lo+hi+1-cut if flip else cut
                if lo<=k<=hi+1:cuts.add(k)
        ls=sorted(cuts)
        logs.extend(logproduct(q,Fx,p)+mp.log(P-p) for p,P in zip(ls,ls[1:]))
    return lse(logs)


def intervals():
    ct=0
    for i in range(42):
        q=12+rng.randrange(39)
        FX=[(rng.choice((F(1,2**90),F(1,119),F(23,117),F(2,3),F(6,5),F(5))),
             F(rng.randrange(-7,14),rng.randrange(2,16)),rng.choice((-1,1)))
            for j in range(1+i%5)]
        l=rng.randrange(q)
        r=rng.randrange(l,q)
        got=interval(q,FX,l,r)
        want=lse(logproduct(q,FX,j) for j in range(l,r+1))
        assert abs(got-want)<mp.mpf(".1")
        ct+=1
    mp.mp.dps=150
    q=2**73+41
    t=F(1,2**340+17)
    f=(t,F(0),1)
    lo=ceil(F(q,11))
    hi=floor(F(q,4))
    assert abs(interval(q,[f],lo,hi)-logproduct(q,[f],lo))<mp.mpf("1e-30")
    mp.mp.dps=70
    return ct+1


def smooth(F):
    q=len(F)
    return q*max(abs(mp.log(F[i]/F[(i+1)%q])) for i in range(q))


def trees():
    checks=0
    for q,n in product((9,12,17,25),(3,4,5)):
        par={i:rng.randrange(i) for i in range(1,n)}
        edge={i:tuple(mp.mpf(rng.randrange(1,40))/20 for j in range(q)) for i in par}
        sign={i:rng.choice((-1,1)) for i in par}
        U={i:tuple(mp.mpf(rng.randrange(1,40))/20 for j in range(q)) for i in range(n)}
        ex={}
        apx={}
        L={}
        step=3
        rep=[(x//step)*step for x in range(q)]
        for i in range(n-1,-1,-1):
            C=[w for w in par if par[w]==i]
            T=tuple(U[i][z]*mp.fprod(ex[w][z] for w in C) for z in range(q))
            V=tuple(U[i][z]*mp.fprod(apx[w][rep[z]] for w in C) for z in range(q))
            if i:
                fn=lambda T,x:sum(T[z]*edge[i][(z-sign[i]*x)%q] for z in range(q))/q
                ex[i]=tuple(fn(T,x) for x in range(q))
                apx[i]=tuple(fn(V,x) for x in range(q))
                L[i]=min(smooth(edge[i]),smooth(U[i])+sum(L[w] for w in C))
                assert smooth(ex[i])<=L[i]+mp.mpf("1e-60")
                checks+=1
            else:
                err=abs(mp.log(sum(T)/sum(V)))
                assert err<=(step-1)*sum(L.values())/q+mp.mpf("1e-60")
                checks+=1
    return checks


if __name__=="__main__":
    mp.mp.dps=70
    print("PASS arbitrary Gaussian intervals / exact tree log smoothness =",
          intervals(),trees())
