#!/usr/bin/env python3
"""Replay exact convex-shell identities on fixed mathematical fixtures.

No external input is read; no factoring or ellipsoid counting routine.
"""
from collections import Counter
from math import gcd,isqrt
from random import Random


def parameters(n):
    tmax=4*n*n+1
    ucap=10*(n+1)**4
    b=2*n*n+1
    vden=8*(tmax+1)**2
    d=8*ucap
    return b,tmax,vden,d*vden


def evaluator(n,w,t):
    x,y,u,v=w
    B,_,D,scale=parameters(n)
    F=(x*y-n)+B*(x*u-y*v-1)
    r=sum(a*a for a in w)
    return scale*(r-t)+D*F+t*t


def expected_roots(n,R):
    ans={}
    for x in range(2,R+1):
        if n%x:
            continue
        y=n//x
        if gcd(x,y)==1:
            ans[(x,y)]=x
    return ans


def exact_boxes():
    coordinate_rows=cnts=0
    for n,R in [(9,3),(15,2),(15,3),(21,3),(21,4),(25,5),
                (27,5),(35,5),(45,5),(45,6)]:
        B,T,D,scale=parameters(n)
        qcap=D//2
        root=Counter()
        total_hi=total_lo=0
        for x in range(2,R+1):
            for y in range(2,n+1):
                r0=x*x+y*y
                f0=x*y-n-B
                for u in range(n):
                    rr=r0+u*u
                    ff=f0+B*x*u
                    for v in range(n):
                        F=ff-B*y*v
                        r=rr+v*v
                        g=D*F+r*r
                        assert r+1<=T and r>=1
                        assert g+scale-2*r+1>qcap
                        assert g-scale+2*r+1<=-qcap
                        # All neighboring fibers are fixed by monotonicity.
                        total_hi+=T-r+(g<=qcap)
                        total_lo+=T-r+(g<=-qcap)
                        q=(-qcap<g<=qcap)
                        assert q==(x*y==n and x*u-y*v==1)
                        if q:
                            root[(x,y)]+=1
                        coordinate_rows+=1
        assert root==expected_roots(n,R)
        assert total_hi-total_lo==sum(root.values())
        assert (total_hi-total_lo)%2==len(root)%2
        cnts+=1
    return coordinate_rows,cnts


def binary_fixture_counts():
    rng=Random(514)
    samples=0
    for n in (9,15,21,27,45,63,105,117,163,315):
        B,T,D,scale=parameters(n)
        for _ in range(100):
            x=rng.randrange(2,isqrt(n)+1)
            y=rng.randrange(2,n+1)
            u=rng.randrange(n)
            v=rng.randrange(n)
            w=(x,y,u,v)
            out=[]
            for cap in (-D//2,D//2):
                left=-1
                right=T
                assert evaluator(n,w,right)<=cap
                while right-left>1:
                    mid=(right+left)//2
                    if evaluator(n,w,mid)<=cap:
                        right=mid
                    else:
                        left=mid
                assert evaluator(n,w,right)<=cap
                if right>0:
                    assert evaluator(n,w,right-1)>cap
                out.append(T-right+1)
            assert out[1]-out[0]==(x*y==n and x*u-y*v==1)
            samples+=1
    return samples


def parity_controls():
    sample_power=(3,5,9,25,27,49,81,121,125)
    for n in sample_power:
        assert not expected_roots(n,isqrt(n))
    checks=0
    for n in (15,21,35,45,63,105,315,675,945,4095):
        unitary=expected_roots(n,isqrt(n))
        assert len(unitary)%2==1
        if n==45:
            ordinary=[x for x in range(2,isqrt(n)+1) if n%x==0]
            assert ordinary==[3,5] and list(unitary)==[(5,9)]
        checks+=1
    return checks,len(sample_power)


if __name__=="__main__":
    print("PASS exact shell coordinates / complete boxes:",*exact_boxes())
    print("PASS independent fiber bisections:",binary_fixture_counts())
    print("PASS odd-half composite / prime-power fixtures:",*parity_controls())
