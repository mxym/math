#!/usr/bin/env python3
"""Exact per-parent pruning, mesh hits, and finite exponent recurrences."""

from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from math import isqrt


def cf(seq):
    p,q,a,b=0,1,1,0
    for z in seq:
        p,q,a,b=p*z+a,q*z+b,p,q
    return p,q


def cuts(p,T,n,centered):
    lo=-((n-1)//2) if centered else 0
    x=sorted(((i*p)%T,i) for i in range(lo,lo+n))
    assert len({a for a,_ in x})==n
    return x+[(T,0)]


def cover_counts():
    parents = all_small = mesh_panels = 0
    for v in (7,8,9,10,11):
        prefix=[1]*v
        p,q=cf(prefix)
        _,Q=cf(prefix+[q+2])
        P,T=cf(prefix+[q+2]+[1]*9)
        for centered in (False,True):
            qcuts=cuts(P,T,q,centered)
            qbreaks=[x for x,_ in qcuts]
            for n in (q+1, isqrt(q*Q), Q//7):
                assert q<n<Q
                c=cuts(P,T,n,centered)
                fine=cuts(P,T,Q,centered)
                fbreaks=[x for x,_ in fine]
                long=[0]*q
                small=[0]*q
                for (a,i),(b,j) in zip(c,c[1:]):
                    h=bisect_right(qbreaks,a)-1
                    assert b<=qbreaks[h+1]
                    if (i-j)%q:
                        long[h]+=1
                    else:
                        assert fbreaks[bisect_left(fbreaks,a)]==a
                        assert fbreaks[bisect_left(fbreaks,b)]==b
                        small[h]+=bisect_left(fbreaks,b)-bisect_left(fbreaks,a)
                assert all(x==1 for x in long)
                assert all(x*q<=8*n for x in small)
                parents+=q
                all_small+=sum(small)

        r=Q
        mesh=sorted((i*P)%T for i in range(1,r+1))
        for l in (F(10,r),F(23,2*r),F(39,2*r),F(2,7)):
            if not 10<=r*l<=r:
                continue
            for offset in range(37):
                a=F(offset,37)*(1-l)
                b=a+l
                interior=bisect_left(mesh,b*T)-bisect_right(mesh,a*T)
                assert F(interior)>=r*l-4
                mesh_panels+=1
    return parents,all_small,mesh_panels


def exponent_steps():
    panels=steps=max_steps=0
    for k in (F(3,2),F(2),F(5,2),F(8)):
        for d in (F(0),F(1,4),F(1,2),F(4,5)):
            low=1/(d+(1-d)*k)
            for a in (2,4,10,31,88,377):
                s=low+(1-low)/a
                eta=min((k-1)*(1-d)*s*s,
                        s*(d+(1-d)*k)-1)/3
                lam=F(1)
                local=0
                while lam>=s:
                    beta=(lam-d*s+eta)/((1-d)*s)
                    assert 1<beta<k
                    assert lam-d*s-beta*(1-d)*s==-eta
                    nex=(lam+beta-1)/k
                    assert 0<nex<lam
                    local+=1
                    lam=nex
                assert lam-s<0
                panels+=1
                steps+=local
                max_steps=max(max_steps,local)
    return panels,steps,max_steps


if __name__=="__main__":
    print("pruned parent panels / within-hull children / strict-span mesh tests:",
          *cover_counts())
    print("finite exponent panels / recurrence steps / maximum steps:",
          *exponent_steps())
