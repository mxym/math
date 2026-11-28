#!/usr/bin/env python3
"""Raw carries and deck-transformed carries compared at exact compatible times."""
from itertools import product


def apply(phase,x):  # sign times J
    a,b=x
    return phase*(a+b),phase*b


def unapply(phase,x):
    a,b=x
    return phase*(a-b),phase*b


def step(data,digits,signs,reverse):
    out={1:set(),-1:set()}
    for h,points in data.items():
        for sign in signs:
            T=out[h*sign]
            for x,y in points:
                if reverse:
                    T.update(unapply(sign,(x-a,y-b)) for a,b in digits)
                else:
                    u,v=apply(sign,(x,y))
                    T.update((u+a,v+b) for a,b in digits)
    return out


def gauge(h,x):
    # Lift gauge at phase -1 is the path represented by -J.
    return x if h==1 else unapply(-1,x)


def ungauge(h,x):
    return x if h==1 else apply(-1,x)


def suite():
    sym=tuple(product(range(-1,2),repeat=2))
    nonsym=sym+((3,2),)
    phasechecks=gaugechecks=duplicates=0
    for digits in (sym,nonsym):
        for reverse in (False,True):
            P={1:{(0,0)},-1:set()}
            Q={1:set(),-1:{(0,0)}}
            pure=P
            for _ in range(8):
                P=step(P,digits,(1,-1),reverse)
                Q=step(Q,digits,(1,-1),reverse)
                pure=step(pure,digits,(1,),reverse)
                assert P[1] and P[-1]
                for h in (1,-1):
                    assert P[h]==Q[-h]
                    phasechecks+=1
                    X={gauge(h,x) for x in P[h]}
                    Y={gauge(-h,x) for x in Q[-h]}
                    assert {gauge(-h,ungauge(h,x)) for x in X}==Y
                    gaugechecks+=len(X)
                    if digits==sym:
                        assert P[h]==pure[1]
                assert P[1].intersection(P[-1])
                duplicates+=len(P[1].intersection(P[-1]))
    return phasechecks,gaugechecks,duplicates


print("exact phase matches, transformed gauge carries, and duplicate counts:",*suite())
