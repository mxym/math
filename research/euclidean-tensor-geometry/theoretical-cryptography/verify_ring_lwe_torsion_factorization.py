#!/usr/bin/env python3
"""Synthetic torsion-incidence, theta-comparison and separator checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm,prod
from random import Random

import mpmath as mp

rng=Random(354454)


def zeroblocks(f,ij):
    lam,p,b=f
    return lam,p,tuple(0 if i in ij else z for i,z in enumerate(b))


def pair(f,j,k):
    return [(s,zeroblocks(a,ij)) for a in f
            for s,ij in [(1,()),(1,(j,k)),(-1,(j,)),(-1,(k,))]]


def normcmp(f,g):
    J=range(len((f or g)[0][2]))
    return ([(1,a) for a in f]+[(-1,zeroblocks(a,J)) for a in f]
           +[(-1,a) for a in g]+[(1,zeroblocks(a,J)) for a in g])


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def index(cols):
    return gcd(*(det(a,b) for a,b in combinations(cols,2)))


def terms(orders,sg):
    D=lcm(*(lam.denominator for s,(lam,p,b) in sg))
    out=[(s,int(D*lam),m*p,tuple(m*z for z in b))
         for s,(lam,p,b) in sg for m in (1,-1)]
    M=lcm(2,*orders,*(p.denominator for s,a,p,b in out))*lcm(*(a for s,a,p,b in out))
    return M,out


def nrg(orders,sg):
    M,bin=terms(orders,sg)
    rows=[]
    for s,a,p,b in bin:
        h=M*(F(1,2)-p)
        assert h.denominator==1
        rows.append((s,a,int(h),tuple(M//n*z for n,z in zip(orders,b))))
    E=0
    for u,(s,a,c,b) in enumerate(rows):
        for v,(S,A,C,B) in enumerate(rows):
            col=[(M,0),(0,M),(a,A),*zip(b,B)]
            i=index(col)
            if index(col+[(c,C)])==i:
                n0=i*prod(orders)
                assert n0%M==0
                E+=s*S*(n0//M)
    assert E>=0
    return E


def brute(orders,sg):
    M,bin=terms(orders,sg)
    E=0
    for x in product(*(range(n) for n in orders)):
        t=Counter()
        for s,a,p,b in bin:
            z=p+sum(F(j*c,n) for j,c,n in zip(x,b,orders))
            for k in range(a):
                v=(F(1,2)-z+k)*M/a
                assert v.denominator==1
                t[int(v)%M]+=s
        E+=sum(y*y for y in t.values())
    return E


def rat(z):
    return mp.mpf(z.numerator)/z.denominator


def wr(orders,ff,t,x):
    val=mp.mpf(0)
    for lam,p,b in ff:
        u=rat(p+sum(F(j*c,n) for j,c,n in zip(x,b,orders)))
        t0=t*rat(lam)
        # jtheta is an independent scalar theta evaluation, not root counting.
        val+=mp.log(mp.jtheta(3,mp.pi*u,mp.exp(-t0)))
    return val


def phase_check():
    ct=[0,0,0]
    for i in range(85):
        ns=[(2,3),(2,4,3),(3,3),(2,2,5)][i%4]
        Ff=[(F(rng.choice((1,2,3,4)),rng.choice((1,2,3))),
             F(rng.randrange(5),rng.choice((2,3,4,5))),
             tuple(rng.randrange(n) for n in ns))
            for j in range(1+i%5)]
        if i%10==0:
            Ff=[(F(2,3),F(1,5),(1,1)+(0,)*(len(ns)-2)),
                (F(2,3),F(7,10),(1,1)+(0,)*(len(ns)-2))]
        for j,k in combinations(range(len(ns)),2):
            sg=pair(Ff,j,k)
            E=nrg(ns,sg)
            assert E==brute(ns,sg)
            ct[E!=0]+=1
            if i%5:continue
            vv=mp.mpf(0)
            for x in product(*(range(n) for n in ns)):
                xx=lambda bs:tuple(0 if a in bs else c for a,c in enumerate(x))
                for t in (mp.mpf(".73"),mp.mpf("1.26")):
                    z=wr(ns,Ff,t,x)-wr(ns,Ff,t,xx((j,)))-wr(ns,Ff,t,xx((k,)))+wr(ns,Ff,t,xx((j,k)))
                    vv=max(vv,abs(z))
            assert (vv>mp.mpf("1e-36"))==(E>0)
            ct[2]+=1
    return tuple(ct)


def wide_alias():
    seen=0
    for ns,l in [((6,),F(3,10)),((2,3),F(2,5)),
                 ((2**140,3**101,5**51),F(2**160+3,3**70+1))]:
        b=(1,)*len(ns)
        for ph in (F(0),F(2,13),F(41,231)):
            f=[(l,ph,b),(l,ph+F(1,2),b)]
            g=[(2*l,2*ph+F(1,2),tuple(2*z for z in b))]
            bad=[(2*l,2*ph+F(1,2)+F(1,3),tuple(2*z for z in b))]
            assert nrg(ns,normcmp(f,g))==0
            assert nrg(ns,normcmp(f,bad))>0
            seen+=1
    return seen


def separators():
    ns=(2,3,5,4)
    f=[(F(1),F(0),(1,0,0,1)),(F(1),F(1,2),(1,0,0,1)),
       (F(2,3),F(1,4),(0,1,1,0)),
       (F(4,3),F(1,5),(0,0,2,1))]
    edges={(j,k) for j,k in combinations(range(4),2) if nrg(ns,pair(f,j,k))}
    assert edges=={(1,2),(2,3)}
    counts=[]
    for t in map(mp.mpf,(".31",".97","2.4")):
        E=mp.mpf(0)
        for x in product(*(range(n) for n in ns)):
            xx=lambda B:tuple(c if j in B else 0 for j,c in enumerate(x))
            a=wr(ns,f,t,x)
            b=sum(wr(ns,f,t,xx(B)) for B in ((0,),(1,2),(2,3)))
            b-=sum(wr(ns,f,t,xx(B)) for B in ((),(2,)))
            assert abs(a-b)<mp.mpf("1e-37")
            E+=mp.exp(a)/prod(ns)
        l=lambda b,c:mp.exp(wr(ns,f,t,(0,b,c,0)))
        r=lambda c,d:mp.exp(wr(ns,f,t,(0,0,c,d))-wr(ns,f,t,(0,0,c,0)))
        T=sum(sum(l(b,c) for b in range(3))/3*sum(r(c,d) for d in range(4))/4 for c in range(5))/5
        assert abs(mp.log(E/T))<mp.mpf("1e-37")
        counts.append(prod(ns))
    return tuple(counts)


if __name__=="__main__":
    mp.mp.dps=50
    print("PASS root intersections / huge-width identities / anchored tree =",
          phase_check(),wide_alias(),separators())
