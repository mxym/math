#!/usr/bin/env python3
"""Whole quotient-ring checks and exact arithmetic models for four profiles."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def v(x,p,L):
    if x%p**L==0:
        return L
    a=0
    while x%p==0:
        x//=p;a+=1
    return a


def geom(p,h):
    return (1-F(1,p))*F(1,p**h)


def pair(p,a,u,w):
    if u==w:
        if u<a:
            return geom(p,u)
        if u==a:
            return F(1,p**a)*(1-F(2,p))
    if min(u,w)==a and max(u,w)>a:
        return geom(p,max(u,w))
    return F(0)


def bad_central(p,a,h):
    u,v,w=h
    k=min(u,w)
    if v<k:return F(0)
    u,v,w=u-k,v-k,w-k
    q=F(1,p)
    if w==0:return q**(2*k)*(1-q)*pair(p,a,u,v)
    if u==v==0:return q**(2*k)*(1-q)*geom(p,w)
    return F(0)


def vblocks(p,h):
    u,w=h;q=F(1,p)
    if u==w:
        return q**(3*u)*(1-2*q*q+q**3)
    return (1-q*q)*(1-q)*q**(2*max(u,w)+min(u,w))


def affine_missing(p,h):
    if h==(0,0,0):
        return 1-F(3,p)
    if sum(x>0 for x in h)==1:
        return geom(p,max(h))
    return F(0)


def raw_panels():
    panels=pts=cells=0
    def check(p,L,n,m,obs,want):
        nonlocal panels,pts,cells
        q=p**L
        tab=Counter(tuple(v(y,p,L) for y in obs(*x))
                    for x in product(range(q),repeat=n))
        for h in product(range(L),repeat=m):
            assert F(tab[h],q**n)==want(h),(p,L,h,tab[h],want(h))
            cells+=1
        panels+=1;pts+=q**n
    for p,L in ((2,5),(3,4),(5,5)):
        for a in range(L-1):
            check(p,L,1,2,lambda x:(x,x-p**a), lambda h:pair(p,a,*h))
    for p,L in ((2,4),(3,3),(5,2)):
        for a in range(L):
            check(p,L,2,3,lambda x,y:(x,x+p**a*y,y),lambda h:bad_central(p,a,h))
        check(p,L,3,2,lambda x,y,z:(p**min(v(x,p,L),v(y,p,L)),
                                    p**min(v(z,p,L),v(y,p,L))),
              lambda h:vblocks(p,h))
    for p,L in ((3,4),(5,3),(7,2)):
        check(p,L,2,3,lambda x,y:(x,x+p*y-1,2*x+p*y-1), lambda h:affine_missing(p,h))
    return panels,pts,cells


def pair_value(q,a,X,Y):
    R=1-F(1,q);xy=X*Y/q
    V=R*sum(xy**j for j in range(a)) + (1-F(2,q))*xy**a
    return V+R*xy**a*(X/(q-X)+Y/(q-Y))


def central_value(q,a,X,Y,Z):
    R=1-F(1,q)
    num=R*pair_value(q,a,X,Y)+R*R*Z/(q-Z)
    return num/(1-X*Y*Z/q**2)


def order_controls():
    count=0
    for q in (4,9,25,49):
        M=int(q**0.5); assert M*M==q
        for a in range(4):
            for d in (100,1000,10000):
                t=F(d-1,d)
                # The unrelated coincident-pole factors for x, x-p^a
                # cannot contribute order two at (q,q).
                V=pair_value(q,a,q*t,q*t)*(1-t)
                limit=2*(1-F(1,q))*q**a
                assert limit/2<V<2*limit
                # x and the full central triple are nested: order two
                # at (q,sqrt(q),sqrt(q)), even when p-adic slopes coalesce.
                W=central_value(q,a,q*t,M*t,M*t)*(1-t)**2
                scale=(1-F(1,q))**2*M**a/3
                assert scale/2<W<2*scale
                count+=2
    return count


if __name__=="__main__":
    print("Whole quotient profiles / ambient residue tuples / exact cells:",*raw_panels())
    print("Affine-incompatible and central-compatible positive-order checks:",order_controls())
