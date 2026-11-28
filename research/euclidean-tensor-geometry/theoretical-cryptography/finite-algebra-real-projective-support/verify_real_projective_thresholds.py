#!/usr/bin/env python3
"""Exact moment-oracle tests for output-sensitive chart and collision checks."""
from collections import Counter
from fractions import Fraction as Q
from random import Random


def reduce(rows,n):
    rows=[list(map(Q,row)) for row in rows]
    r=0
    for j in range(n):
        i=next((i for i in range(r,len(rows)) if rows[i][j]),None)
        if i is None:
            continue
        rows[r],rows[i]=rows[i],rows[r]
        x=rows[r][j]
        rows[r]=[a/x for a in rows[r]]
        for i,row in enumerate(rows):
            if i!=r and row[j]:
                x=row[j]
                rows[i]=[a-x*b for a,b in zip(row,rows[r])]
        r+=1
    return r,rows


def solve(H,b):
    n=len(H)
    r,R=reduce([row+[z] for row,z in zip(H,b)],n)
    assert r==n
    return [row[-1] for row in R]


def poly_evaluation(c,x):
    return sum(v*x**i for i,v in enumerate(c))


def root_product(roots):
    p=[Q(1)]
    for x in roots:
        p=[a-x*b for a,b in zip([Q(0)]+p,p+[Q(0)])]
    return p


def dir(v):
    p=next((a for a in v if a),None)
    return tuple(a/p for a in v) if p is not None else None


def linear(row,t):
    return sum(a*t**i for i,a in enumerate(row))


def diagnostic(U,B,D):
    m=2*D+2
    P=[sum(a**j*b**(m-j) for a,b in zip(U,B)) for j in range(2*D+1)]
    r,_=reduce([[P[i+j] for j in range(D+1)] for i in range(D+1)],D+1)
    if r==D+1:
        return None
    if not r:
        return r,[Q(1)],[],P
    H=[[P[i+j] for j in range(r)] for i in range(r)]
    C=solve(H,[-P[r+j] for j in range(r)])+[Q(1)]
    return r,C,H,P


def chart_support(F,k,D,stats):
    m=2*D+2
    for tb in range((k-1)*D+1):
        B=[linear(v,tb) for v in F]
        covers=True
        for i in range(k):
            U=[v[i] for v in F]
            out=diagnostic(U,B,D)
            if out is None:
                stats["chart rank"]+=1
                return None
            r,C,_,_=out
            z=sum(c*d*sum(a**(j+l+2)*b**(2*r-j-l) for a,b in zip(U,B))
                  for j,c in enumerate(C) for l,d in enumerate(C))
            assert z==sum(a**(2*r+2) for a,b in zip(U,B) if not b)
            covers &= (z==0)
        if covers:
            break
        stats["infinity reject"]+=1
    else:
        return None

    for ta in range((k-1)*D*(D-1)//2+1):
        A=[linear(v,ta) for v in F]
        out=diagnostic(A,B,D)
        if out is None:
            stats["scalar rank"]+=1
            return None
        r,C,H,P=out
        if not r:
            return tb,ta,C,[[Q(0)] for _ in range(k)]
        coords=[]
        for i in range(k):
            U=[v[i] for v in F]
            E=[sum(u*a**j*b**(m-j-1) for u,a,b in zip(U,A,B)) for j in range(r)]
            c=solve(H,E)
            v=sum(u*u*b**(m-2) for u,b in zip(U,B))-2*sum(x*y for x,y in zip(c,E))
            v+=sum(x*y*P[j+l] for j,x in enumerate(c) for l,y in enumerate(c))
            assert v==sum(b**m*(u/b-poly_evaluation(c,a/b))**2
                          for u,a,b in zip(U,A,B) if b)
            if v:
                stats["variance reject"]+=1
                break
            coords.append(c)
        if len(coords)==k:
            return tb,ta,C,coords
    return None


rng=Random(86401)
examples=[(2,[]),(3,[(0,0,0),(0,0,0)]),(1,[(3,),(-2,),(0,)]),
          (3,[(0,1,0),(0,0,1),(0,2,0), (0,0,0)]),
          # With B=F1 and A=F1 the fibre cannot separate the two directions.
          (3,[(1,1,0),(1,0,1),(0,0,0)]),
          (3,[(1,1,1),(0,1,0),(0,0,1),(1,2,0)])]
for _ in range(64):
    k=rng.randrange(2,5)
    f=[]
    for _ in range(rng.randrange(1,7)):
        v=tuple(Q(rng.randrange(-3,4),rng.randrange(1,4)) for j in range(k))
        for t in range(rng.randrange(1,4)):
            c=rng.randrange(-4,5)
            f.append(tuple(c*a for a in v))
    examples.append((k,f))

tested=fail=deg=0
stats=Counter()
for k,f in examples:
    F=[tuple(map(Q,row)) for row in f]
    w={d for v in F if (d:=dir(v)) is not None}
    r=len(w)
    for D in sorted({1,2,max(1,r-1),max(1,r),r+1}):
        got=chart_support(F,k,D,stats)
        assert (got is None)==(r>D)
        tested+=1
        if got is None:
            fail+=1
            continue
        tb,ta,C,R=got
        desired={linear(v,ta)/linear(v,tb):tuple(a/linear(v,tb) for a in v) for v in w}
        assert len(desired)==r and C==root_product(sorted(desired))
        assert all(tuple(poly_evaluation(c,s) for c in R)==p for s,p in desired.items())
        deg+=r
assert all(stats[x] for x in ("infinity reject","variance reject","chart rank"))
print(f"PASS: {tested} exact projective threshold trials, {fail} certified excesses, {deg} reconstructed rational representatives; infinity and variance rejections")
