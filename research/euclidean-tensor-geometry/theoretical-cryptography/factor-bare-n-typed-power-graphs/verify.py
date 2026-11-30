#!/usr/bin/env python3
"""Arithmetic checks of abstract typed graph normalization and summaries.

Fixed and generated inputs only, no integer factorization interface.
"""
from collections import deque
from fractions import Fraction as Q
from math import isqrt, prod


SC = (Q(1), Q(3, 2), Q(1, 2))
R = Q(3, 2)
BASE_GRAPH = (
    (0, 3), (1, 4), (2, 3), (0, 4),
    (1, 5), (2, 5), (3, 7), (4, 6), (5, 8),
    (3, 6), (0, 7), (4, 9), (8, 10),
    (5, 9), (6, 10), (7, 11), (9, 13),
    (6, 12), (11, 14), (8, 13),
)


def symbolic_case(a,b):
    # Three nodes per grade, none claimed prime. All weights are rationals.
    levels = [i//3 for i in range(15)]
    d = [R**l for l in levels]
    exponents = [16*a*x for x in d]
    assert all(x.denominator==1 for x in exponents)
    center = [2**int(x) for x in exponents]
    types = [i%3 for i in range(15)]
    lam = [SC[i] for i in types]
    x = [int(Q(c,s))+(j*b%17)-8 for j,(c,s) in enumerate(zip(center,lam))]
    y = [s*p for s,p in zip(lam,x)]
    assert min(y)>4096
    eweights = [levels[j]-levels[i] for i,j in BASE_GRAPH]
    assert min(eweights)>=1
    graph = [[] for _ in x]
    for (i,j),w in zip(BASE_GRAPH,eweights):
        k=R**w
        aa,bb=k.numerator,k.denominator
        assert (y[i]-48)**aa <= y[j]**bb <= (y[i]+48)**aa
        graph[i].append((j,w))
        graph[j].append((i,-w))
    label={0:0}
    frontier=deque([0])
    while frontier:
        i=frontier.popleft()
        for j,w in graph[i]:
            k=label[i]+w
            if j in label:
                assert label[j]==k
            else:
                label[j]=k
                frontier.append(j)
    assert [label[i] for i in range(15)]==levels
    h=R.denominator**max(levels)
    for w in d:
        assert (h*w).denominator==1
    mult=[1+((i+b*4)%3) for i in range(15)]
    ni=prod(p**m for p,m in zip(x,mult))
    ts=[sum(m for i,m in enumerate(mult) if types[i]==j) for j in range(3)]
    sd=sum(e*m for e,m in zip(d,mult))
    assert (h*sd).denominator==1 and sum(ts)==sum(mult)
    # Exact hS-th power comparison in the aggregate root window.
    sy=ni**h*prod(l**(h*m) for l,m in zip(SC,ts))
    assert sy==prod(v**(h*m) for v,m in zip(y,mult))
    hs=int(h*sd)
    err=14*48
    assert (y[0]-err)**hs <= sy <= (y[0]+err)**hs
    return len(BASE_GRAPH)


def check_small():
    arr=(5,7,37)
    assert all(not any(p%d==0 for d in range(2,isqrt(p)+1)) for p in arr)
    pp=lambda x:x*x+12
    mm=lambda x:max(1,x*x-12)
    assert pp(arr[0])==arr[2]==mm(arr[1])
    assert all(f(i) not in arr[:2] for i in range(1,12) for f in (pp,mm))
    assert pp(12)>arr[-1] and mm(12)>arr[-1]
    assert all(f(x+b)>=f(x) for x in range(1,15) for b in (1,2)
               for f in (pp,mm))
    assert (arr[0]*arr[1]*arr[2])==1295


if __name__=="__main__":
    check_small()
    c=e=0
    for a in (1,2,3):
        for b in range(1,14):
            e+=symbolic_case(a,b)
            c+=1
    print("PASS fixed split-origin fixture; exact graphs / oriented edges:",c,e)
