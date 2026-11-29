#!/usr/bin/env python3
"""Exact finite checks for FactorMeanExcitationThreshold.md."""
from fractions import Fraction as F
from itertools import product
from math import ceil

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scl(a,r):
    return a[0]*r,a[1]*r


def im(a):
    return -a[1],a[0]


def norm(a):
    return a[0]*a[0]+a[1]*a[1]


ZERO=(F(0),F(0))
ONE=(F(1),F(0))
VAC=(ONE,ZERO,ZERO,ZERO)


def rev_or_tree(n):
    pairs=[]
    held=list(range(n))
    count=n
    while len(held)>1:
        fresh=[]
        for u,v in zip(held[::2],held[1::2]):
            pairs.append((u,v,count))
            fresh.append(count)
            count+=1
        if len(held)%2:
            fresh.append(held[-1])
        held=fresh
    return pairs,held[0],count


def OR_checks():
    T=0
    for n in range(1,9):
        pairs,output,r=rev_or_tree(n)
        for x in range(1<<n):
            P=[x>>i&1 for i in range(n)]+[0]*(r-n)
            origin=P.copy()
            for a,b,d in pairs:
                P[d]^=P[a]
                if x==0:
                    assert not any(P)
                P[d]^=P[b]
                P[d]^=P[a]*P[b]
                if x==0:
                    assert not any(P)
            assert P[output]==bool(x)
            for a,b,d in reversed(pairs):
                P[d]^=P[a]*P[b]
                P[d]^=P[b]
                P[d]^=P[a]
            assert P==origin
            T+=1
    return T


def aa(v,c,s):
    # e^{i theta A}, basis (flag0 work0, flag0 work1, flag1 work0, flag1 work1).
    u,w,x,y=v
    return (add(scl(u,c),scl(im(x),s)),w,
            add(scl(x,c),scl(im(u),s)),y)


def V(v,h,k,sign=1):
    a,b,c,d=v
    return a,b,scl(im(add(scl(c,h),scl(d,k))),sign),scl(im(add(scl(c,k),scl(d,-h))),sign)


def bb(v,c,s,h,k):
    return V(aa(V(v,h,k,-1),c,s),h,k)


def apply_comm(v,c,s,h,k):
    # rightmost-first product A B A^-1 B^-1.
    v=bb(v,c,-s,h,k)
    v=aa(v,c,-s)
    v=bb(v,c,s,h,k)
    return aa(v,c,s)


def weak_comm_subleading():
    # Direct exact action against the identity plus commutator term,
    # with a rational upper bound on theta from 2 atan(1/m).
    triples=[]
    for u,v in ((3,4),(5,12),(7,24),(0,1)):
        # List ordinary rational unit rotations for the Hermitian reflection.
        h=F(u*u-v*v,u*u+v*v)
        k=F(2*u*v,u*u+v*v)
        for m in (30,80,100,177):
            c=F(m*m-1,m*m+1)
            s=F(2*m,m*m+1)
            q=apply_comm(VAC,c,s,h,k)
            assert sum(map(norm,q))==1
            # theta^2 differs from s^2 by O(theta^4); using s^2
            # gives the same absolute 48 theta^3 comparison bound.
            target=((F(1),-2*h*s*s),ZERO,ZERO,ZERO)
            err2=sum(norm(add(x,scl(y,-1))) for x,y in zip(q,target))
            assert err2<48**2*F(2,m)**6
            triples.append((c,s,h,k,q))
    return triples


def sector_checks():
    data=weak_comm_subleading()
    T=0
    for q,L,case in product((3,4,9),(1,2,4),data):
        c,s,h,k,_=case
        site=[VAC for _ in range(q)]
        prior=VAC
        for _ in range(L):
            prior=apply_comm(prior,c,s,h,k)
        for j in range(q):
            # Each exact off-sector macro is V (identity) V^-1.
            before=site.copy()
            for _ in range(L):
                site=[apply_comm(v,c,s,h,k) if i==j else V(V(v,h,k,-1),h,k)
                      for i,v in enumerate(site)]
            assert all(v==before[i] for i,v in enumerate(site) if i!=j)
        assert all(v==prior for v in site)
        p=sum(sum(norm(a) for a in v[1:]) for v in site)/q
        assert p==sum(norm(a) for a in prior[1:])
        T+=1
    return len(data),T


def resource():
    cnt=0
    for g,m,q in product((F(1,12),F(1,100),F(1,2**20)),
                         (0,1,3,15,64), (16,25,64,100)):
        if q<m:
            continue
        N=2*q+m
        M=max(10**4,ceil(10**6*N/g))
        eta=min(F(1,q*q),g/(1000*N))
        e=eta+F(72,M)
        assert g/200+F(10,M*M) <=g/50
        assert (1+F(11,7))*g/50 <=g/16
        assert m*e*e<g/1000
        assert F(2,3)+g/2+2*q*eta+m*e*e <F(2,3)+g
        assert F(1,q)+2*eta<=F(6,N)
        assert e*e<=F(6,N)
        assert eta+F(64,M)<=g/100
        assert (F(2,3)+g/3)*(1-g/32)-g/100>F(2,3)
        assert g/32+g/100<F(1,3)
        cnt+=1
    return cnt


if __name__ == "__main__":
    print("EXACT reversible OR cases",OR_checks())
    print("EXACT weak commutator/sector-addressing cases",*sector_checks())
    print("EXACT rational resource and gap corners",resource())
    print("PASS")
