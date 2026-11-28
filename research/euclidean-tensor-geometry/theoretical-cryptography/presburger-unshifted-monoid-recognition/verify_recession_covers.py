#!/usr/bin/env python3
"""Exact two-dimensional checks of the recession and anchored-cover steps."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, gcd

def dot(a,x):
    return sum(s*t for s,t in zip(a,x))

A=((1,0),(0,1),(1,-1),(1,1))
AX=((( -1,0),0),((0,-1),0))

def inside(x, rows):
    return all(dot(a,x)<=b for a,b in rows)

def divide(v):
    d=gcd(*v)
    return tuple(s//d for s in v) if d else v

def boundary(rows):
    rays={(1,0),(0,1)}
    for (a,b),_ in rows:
        rays.update(divide(v) for v in ((-b,a),(b,-a)) if min(v)>=0 and any(v))
    return sorted(rays, key=lambda v:Q(v[1],sum(v)))

def vertex_set(rows):
    pts=set()
    for ((a,b),u),((c,d),v) in combinations(rows,2):
        det=a*d-b*c
        if det:
            p=(Q(u*d-b*v,det),Q(a*v-u*c,det))
            if inside(p,rows):
                pts.add(p)
    return pts

def gen(vs, bound):
    S={(0,0)}
    queue=[(0,0)]
    while queue:
        u=queue.pop()
        for v in vs:
            x=tuple(a+b for a,b in zip(u,v))
            if max(x)<=bound and x not in S:
                S.add(x)
                queue.append(x)
    return S

S1=lambda x,y: (x>=y and (x-y)%2==0) or (x==0 and y%3==0)
S2=lambda x,y: (x==y==0) or (y==0 and x>=3)
S3=lambda x,y: (x==y==0) or (x>=1 and y>=1)
S4=lambda x,y: (x==y==0) or (x+y==1)
cases=((S1,0,6,True),(S2,3,1,True),(S3,1,1,False),(S4,1,1,False))
num_cells=nsamples=nbases=nrepr=0
dilation_witness=False
recession_witness=False
for S,B,M,positive in cases:
    q=M*(B//M+1)
    reprs=set()
    for pat in product(range(-B-1,B+2),repeat=len(A)):
        rows=list(AX)
        for a,b in zip(A,pat):
            if b<=B:
                rows.append((a,b))
            if b>=-B:
                rows.append((tuple(-t for t in a),-b))
        VV=vertex_set(rows)
        if not VV:
            continue  # no lines; a nonempty cell has a vertex
        K=[(a,0) for a,_ in rows]
        rays=[tuple(q*t for t in z) for z in boundary(K) if inside(z,K)]
        ray_box=tuple(sum(v[i] for v in rays) for i in range(2))
        U=tuple(ceil(max(p[i] for p in VV))+ray_box[i] for i in range(2))
        points=[x for x in product(*(range(a+1) for a in U))
                     if inside(x,rows) and S(*x)]
        if not points:
            continue
        num_cells+=len({tuple(t%M for t in x) for x in points})
        # The arrangement, not only the extreme rays of K, tests all signs.
        ray_signs=[v for v in boundary(K) if inside(v,K)]
        tests=ray_signs+[tuple(a+b for a,b in zip(v,w)) for v,w in zip(ray_signs,ray_signs[1:])]
        nsamples+=len(tests)
        for v in tests:
            if not S(*(q*t for t in v)):
                assert S is S3
                recession_witness=True
        if positive:
            assert all(S(*(q*t for t in v)) for v in tests)
            Gset={v for v in product(*(range(0,a+1,q) for a in ray_box)) if inside(v,K)}
            for u in points:
                reprs.add(tuple(sorted(Gset|{u})))
                nbases+=1
        elif S is S4:
            if any(not S(*(2*t for t in v)) for v in points):
                dilation_witness=True
    if positive:
        bound=24
        found=set().union(*(gen(v,bound) for v in reprs))
        assert found == {x for x in product(range(bound+1),repeat=2) if S(*x)}
        nrepr+=len(found)
assert dilation_witness and recession_witness
print(f"retained lattice cells={num_cells}; recession sign probes={nsamples}; bounded bases={nbases}")
print(f"exact clipped reconstructed points={nrepr}; independent dilation and recession failures")
