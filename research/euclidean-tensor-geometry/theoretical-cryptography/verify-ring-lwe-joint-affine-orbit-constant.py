#!/usr/bin/env python3
"""Exact algebra checks for the affine signed-orbit degree formula."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random


def mat(M,x,q):
    return tuple(sum(a*b for a,b in zip(row,x))%q for row in M)


def shift(x,q):
    return ((-x[-1])%q,)+x[:-1]


def orbit(v,q):
    pts=[]
    for _ in range(2*len(v)):
        pts.append(v)
        v=shift(v,q)
    assert len(set(pts))==len(pts)
    return min(pts)


def check_graph(T,q):
    d=len(T)
    pts=tuple(product(range(q),repeat=d))[1:]
    image={v:mat(T,v,q) for v in pts}
    if len(set(image.values()))!=len(pts) or (0,)*d in image.values():
        return None
    O={v:orbit(v,q) for v in pts}
    corners=defaultdict(set)
    by_sources=defaultdict(set)
    by_targets=defaultdict(set)
    for v in pts:
        x=O[image[v]]
        y=O[v]
        corners[x,y].add(v)
        by_sources[x].add(y)
        by_targets[y].add(x)
    alpha=max(map(len,by_sources.values()))
    beta=max(map(len,by_targets.values()))
    D=max(alpha,beta)
    p=F(2*d,q**d)
    edge=p/D
    row={s:p-edge*len(by_sources[s]) for s in by_sources}
    col={s:p-edge*len(by_targets[s]) for s in by_targets}
    row[None]=col[None]=F(1,q**d)
    assert min(row.values())>=0 and min(col.values())>=0
    assert sum(row.values())==sum(col.values())==1-edge*len(corners)
    for C in corners.values():
        assert all(tuple(-x%q for x in v) in C for v in C)
    return D,len(corners),alpha!=beta


if __name__=="__main__":
    tot=Counter()
    edges=disparate=0
    rng=Random(52016)
    for q,d in ((3,2),(5,2),(3,4),(5,4)):
        if d==2:
            mats=(tuple(tuple(a[i*d:(i+1)*d]) for i in range(d))
                   for a in product(range(q),repeat=d*d))
        else:
            mats=(tuple(tuple(rng.randrange(q) for _ in range(d))
                        for _ in range(d)) for _ in range(100))
        for T in mats:
            z=check_graph(T,q)
            if z is not None:
                D,e,diff=z
                assert 1<=D<=d
                tot[D]+=1
                edges+=e
                disparate+=diff
    print("PASS exact graph allocations and conjugate contacts:",sorted(tot.items()),edges,disparate)
