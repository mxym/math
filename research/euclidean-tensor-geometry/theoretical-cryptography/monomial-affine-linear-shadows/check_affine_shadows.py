#!/usr/bin/env python3
"""Exact affine-shadow rank tests on factored integer exponent panels."""
from fractions import Fraction as F
from itertools import product
from random import Random

def rank(words):
    rows=[list(map(F,row)) for row in words]
    r=0
    for j in range(len(rows[0])):
        k=next((k for k in range(r,len(rows)) if rows[k][j]),None)
        if k is None:continue
        rows[k],rows[r]=rows[r],rows[k]
        z=rows[r][j]
        rows[r]=[x/z for x in rows[r]]
        for k in range(r+1,len(rows)):
            z=rows[k][j]
            if z: rows[k]=[x-z*y for x,y in zip(rows[k],rows[r])]
        r+=1
        if r==len(rows):break
    return r

def mat(h,s,rng):
    return tuple(tuple(rng.randrange(-2,3) for j in range(s)) for i in range(h))
def mvu(A,u):return tuple(sum(x*y for x,y in zip(row,u)) for row in A)
def mon(q,v):
    r=F(1)
    for a,n in zip(q,v):r*=F(a)**n
    return r

def shadows():
    rng=Random(652)
    tests=len_grid=all_classes=dedup=0
    for t in range(114):
        h=1+t%3
        s=2+t%2
        d=1+(t//3)%2
        q=(4,9,25)[:h]
        Z=mat(h,s,rng)
        steps=tuple(mat(h,s,rng) for _ in range(d))
        if t%5==0:
            # Force a genuine mixed-direction equality on the
            # first two coordinates, retaining varying gauges.
            steps=tuple(tuple((row[0],row[0])+row[2:] for row in D)
                        for D in steps)
        U=rng.sample(list(product((-1,0,1),repeat=s)),7)
        keys=[tuple(mvu(D,u) for D in steps) for u in U]
        norms=[mon(q,mvu(Z,u)) for u in U]
        axes=[sorted({mon(q,v[j]) for v in keys}) for j in range(d)]
        grid=list(product(*(range(len(L)) for L in axes)))
        exact=[]
        for a in grid:
            Zt=tuple(tuple(Z[r][j]+sum(b*D[r][j] for b,D in zip(a,steps))
                           for j in range(s)) for r in range(h))
            row=[mon(q,mvu(Zt,u)) for u in U]
            for k,r in enumerate(row):
                predicted=norms[k]
                for b,v in zip(a,keys[k]):predicted*=mon(q,v)**b
                assert r==predicted
            exact.append(row)
        assert rank(exact)==len(set(keys))
        for j,k in product(range(len(U)),repeat=2):
            if keys[j]==keys[k]:
                assert all(row[j]*norms[k]==row[k]*norms[j] for row in exact)
        tests+=1;len_grid+=len(grid);all_classes+=len(set(keys))
        dedup+=len(U)-len(set(keys))
    return tests,len_grid,all_classes,dedup


def powered_test_sets():
    from math import prod
    rng=Random(98)
    ntests=total_points=actual_words=passing=0
    for t in range(100):
        k=1+t%4
        roots=[tuple(rng.randrange(-4,5) for i in range(3)) for _ in range(k)]
        roots=[a if a[0] or a[1] else (1,0,a[2]) for a in roots]
        if t%2==0:
            points=[]
            for a,b,c in roots:
                i,j=rng.randrange(-5,6),rng.randrange(-5,6)
                c=a*i+b*j
                points+= [(i+b*l,j-a*l) for l in range(-4,5)]
            roots=[(a,b,a*points[9*i+4][0]+b*points[9*i+4][1])
                   for i,(a,b,c) in enumerate(roots)]
        else:
            points=[(rng.randrange(-5,6),rng.randrange(-5,6))
                    for _ in range(rng.randrange(20,40))]
        trial=list(points)
        rng.shuffle(trial)
        features=[]
        picked=[]
        for x,y in trial:
            row=[x**a*y**b for a in range(k+1) for b in range(k+1-a)]
            if not features or rank(features+[row])>len(features):
                features.append(row);picked.append((x,y))
        def closed(S):
            return all(not prod(F(2)**(a*x+b*y)-F(2)**c for a,b,c in roots)
                       for x,y in S)
        assert closed(picked)==closed(points)
        assert closed(points)==all(any(a*x+b*y==c for a,b,c in roots)
                                   for x,y in points)
        total_points+=len(points);actual_words+=len(picked);passing+=closed(points)
        ntests+=1
    # Two examples span degree-one features but fail to witness
    # the third point outside the two distinct affine components.
    assert rank([(1,0),(1,1)])==rank([(1,0),(1,1),(1,2)])
    assert rank([(1,0,0),(1,1,1),(1,2,4)])==3
    return ntests,total_points,actual_words,passing

if __name__=="__main__":
    print("Affine panels / Vandermonde grid points / exact characters / collapsed groups:",*shadows())

    print("Powered test panels / candidate points / selected representatives / universal positives:",*powered_test_sets())
