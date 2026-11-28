#!/usr/bin/env python3
"""Finite cyclic-coding proxies: depth and disjoint translations."""

from collections import defaultdict


def fib_proxy(a,depth=14):
    digits=[a]+[1]*(depth-1)
    p,q,u,v=0,1,1,0
    for z in digits:
        p,q,u,v=z*p+u,z*q+v,p,q
    return p,q


def word(t,p,q,n):
    return tuple((t+(j+1)*p)//q-(t+j*p)//q for j in range(-n,n+1))


def partition(p,q,n):
    out=defaultdict(set)
    for t in range(q):
        out[word(t,p,q,n)].add(t)
    return out


def go():
    inclusions=multiplicities=shift_tests=0
    for a in (1,3):
        p,q=fib_proxy(a)
        cache={}
        def byword(n):
            if n not in cache:
                cache[n]=partition(p,q,n)
            return cache[n]
        for n in (12,21,35,51,68):
            by=byword(n)
            assert len(by)==2*n+2 and sum(map(len,by.values()))==q
            for w,members in by.items():
                representative=min(members)
                for v in range(-min(3,n//12),min(3,n//12)+1):
                    z=(representative+v*p)%q
                    a0=byword(n+abs(v))[word(z,p,q,n+abs(v))]
                    a1={(t+v*p)%q for t in members}
                    a2=byword(n-abs(v))[word(z,p,q,n-abs(v))]
                    assert a0<=a1<=a2
                    inclusions+=1
                widths=[]
                for v in range(-n//10,n//10+1):
                    vv={(t+v*p)%q for t in members}
                    assert len(vv)==len(members)
                    widths.append(vv)
                    shift_tests+=1
                assert sum(map(len,widths))==len(set().union(*widths))
                multiplicities+=1
    print("cyclic cylinders / two-sided inclusions / disjoint translates:",
          multiplicities,inclusions,shift_tests)


if __name__=="__main__":
    go()
