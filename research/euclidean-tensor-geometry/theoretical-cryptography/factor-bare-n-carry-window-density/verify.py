#!/usr/bin/env python3
"""Exact checks of toy digit carries; no inputs or factorization interface."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def digitpoly(x,b):
    out=[]
    while x:
        x,d=divmod(x,b)
        out.append(d)
    return out


def rawprod(polys):
    out=[1]
    for p in polys:
        new=[0]*(len(out)+len(p)-1)
        for j,u in enumerate(out):
            for k,v in enumerate(p):
                new[j+k]+=u*v
        out=new
    return out


def carry(w,m,b):
    x=0
    a=[]
    for j in range(m):
        x,z=divmod(x+(w[j] if j<len(w) else 0),b)
        a.append(x)
    assert x==0
    return a


def solve(rows,d):
    a=[list(map(F,row)) for row in rows]
    piv=[]
    i=0
    for j in range(d):
        h=next((k for k in range(i,len(a)) if a[k][j]),None)
        if h is None:
            continue
        a[i],a[h]=a[h],a[i]
        v=a[i][j]
        a[i]=[x/v for x in a[i]]
        for k,q in enumerate(a):
            if k!=i and q[j]:
                v=q[j]
                a[k]=[x-v*y for x,y in zip(q,a[i])]
        i+=1
        piv.append(j)
    if any(not any(row[:d]) and row[-1] for row in a):
        return None
    x=[F(0)]*d
    for i,j in enumerate(piv):
        x[j]=a[i][-1]
    return x


def step(x,a,m):
    if not a:
        return (0,)*m
    v=list(x)
    while len(v)<m:
        v.append(sum(s*c for s,c in zip(v[-len(a):],a)))
    return tuple(v[:m])


def shortest(x,r):
    if not any(x):
        return []
    for d in range(1,r+1):
        s=solve([x[i:i+d+1] for i in range(len(x)-d)],d)
        if s is not None:
            return s
    return None


def grids():
    count=0
    for b in range(2,16):
        target=b*b-b*b//4
        for c,d in product(range(1,b),repeat=2):
            h=Counter(c*i+d*j for i,j in product(range(b),repeat=2))
            best=max(sum(h[v+i] for i in range(b)) for v in h)
            assert best<=target
            if (c,d)==(1,1):
                assert best==target
            count+=1
    return count


def roofs():
    rng=Random(7031)
    count=0
    for b in (2,3,5,8,19):
        for s in range(1,7):
            for rep in range(24):
                vec=[rng.randrange(1,b**rng.randrange(2,13)) for _ in range(s)]
                nn=1
                for x in vec:
                    nn*=x
                m=len(digitpoly(nn,b))
                w=rawprod([digitpoly(x,b) for x in vec])
                k=carry(w,m,b)
                for i,ci in enumerate(k[::-1]):
                    j=m-1-i
                    assert b>=2 and ci>=0
                    assert (w[j] if j<len(w) else 0)<=(b-1)**s*comb(i+s-1,s-1)
                    assert ci<=2**s*b**(s-1)*(i+s)**(s-1)
                    if s==2:
                        assert ci<=(b-1)*(i+1)+1
                    count+=1
    return count


def reverse_modes():
    cnt=0
    rng=Random(702551)
    for d in range(1,5):
        for z in range(4):
            r=d+z
            for it in range(24):
                a=[F(rng.randrange(1,5))]+[F(rng.randrange(-2,3)) for i in range(d-1)]
                s=[F(rng.randrange(-3,4)) for i in range(d)]
                q=step(s,a,4*r+3)
                transient=tuple(F(rng.randrange(-5,6)) for i in range(z))
                high=transient+q
                zeroed=[0]*z+a
                assert step(high[:r],zeroed,len(high))==high
                low=q[::-1]
                p=shortest(low[:2*r],r)
                assert p is not None and step(low[:len(p)],p,len(low))==low
                cnt+=1
    return cnt


def adaptive():
    cases=groups=0
    for b,ell in ((2,6),(2,7),(3,5)):
        t=ell-2
        trials=[x for x in range(b**(ell-1),b**ell) if x%b]
        p=[digitpoly(v,b) for v in trials]
        for r in (1,2):
            h=2*r
            if h>t+1:
                continue
            count=defaultdict(lambda:[0,0])
            pc={}
            for a,v in product(p,repeat=2):
                w=rawprod((a,v))
                m=len(digitpoly(sum(x*b**j for j,x in enumerate(w)),b))
                k=carry(w,m,b)
                seed=tuple(k[:h])
                if seed not in pc:
                    coef=shortest(seed,r)
                    pc[seed] = None if coef is None else step(seed[:len(coef)],coef,t+1)
                pred=pc[seed]
                yes=pred == tuple(k[:t+1])
                key=(tuple(a[:h]),tuple(v[:h]))
                count[key][0]+=1
                count[key][1]+=int(yes)
                if shortest(k[::-1],r) is not None:
                    assert yes
                cases+=1
            theta=F(b*b-b*b//4,b*b)
            for seen,ok in count.values():
                assert ok<=seen*theta**(t-h+1)
                groups+=1
    return cases,groups


if __name__=="__main__":
    print("PASS weighted grid inequalities / high carry positions:",grids(),roofs())
    print("PASS shifted reciprocal modes:",reverse_modes())
    print("PASS toy products / predictable conditional groups:",*adaptive())
