#!/usr/bin/env python3
"""Exact finite checks of the law identities, geometry and derivative."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product, combinations
from random import Random

def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def neg(x): return tuple(-a for a in x)
def minus(x,y): return plus(x,neg(y))
def clean(x): return {k:v for k,v in x.items() if v}
def convolution(f,g):
    out=defaultdict(Q)
    for x,a in f.items():
        for y,b in g.items(): out[plus(x,y)] += a*b
    return clean(out)
def linear(f,g,sign=1):
    return clean({k:f.get(k,0)+sign*g.get(k,0) for k in set(f)|set(g)})
def half(f): return clean({k:Q(v,2) for k,v in f.items()})
def inv(f): return {neg(x):y for x,y in f.items()}

def triples(p,q,r):
    out=defaultdict(Q)
    for (x,a),(y,b),(z,c) in product(p.items(),q.items(),r.items()):
        out[minus(y,x)+minus(z,x)]+=a*b*c
    return clean(out)
def tv(p,q): return sum(map(abs,linear(p,q,-1).values()))/2
def transfer(p,q,sign=1):
    r={tuple(sign*i for i in y):v for y,v in q.items()}
    return min(tv(p,{plus(y,d):v for y,v in r.items()})
               for x,y in product(p,r) for d in [minus(x,y)])
def rank_columns(columns):
    piv={}
    for v in columns:
        v={k:Q(x) for k,x in v.items()}
        while v:
            j=min(v); a=v[j]
            if j in piv:
                v=linear(v,{k:a*x for k,x in piv[j].items()},-1)
            else:
                piv[j]={k:x/a for k,x in v.items()}
                break
    return len(piv)
def slice_law(b,d):
    e=max(x[:d] for x in b)
    sub={x[d:]:v for x,v in b.items() if x[:d]==e}
    z=sum(sub.values())
    return {k:v/z for k,v in sub.items()}

rng=Random(1876)
tests=jac=holes=embedded=0
for D in (1,2,4):
    universe=list(product(range(-2,3) if D==1 else range(-1,2),repeat=D))
    for k in range(1,5):
        for _ in range(20):
            w=rng.sample(universe,min(k+3,len(universe)))
            sites=w[:k]
            nums=[rng.randrange(1,12) for _ in sites]
            p={x:Q(h,sum(nums)) for x,h in zip(sites,nums)}
            b=triples(p,p,p); s=half(linear(b,inv(b))); odd=half(linear(b,inv(b),-1))
            z=(0,)*D
            hm=defaultdict(Q)
            for x,h in s.items(): hm[x[:D]]+=h
            h=clean(hm)
            rhs=linear(convolution(s,s),
                       convolution(convolution({x+z:v for x,v in h.items()},
                                               {z+x:v for x,v in h.items()}),
                                   {x+x:v for x,v in h.items()}),-1)
            assert rhs==convolution(odd,odd)
            assert slice_law(b,D)=={minus(x,min(p)):v for x,v in p.items()}
            tests+=1
            columns=[]
            for t in w:
                v={t:Q(1)}
                columns.append(linear(linear(triples(v,p,p),triples(p,v,p)),triples(p,p,v)))
                holes+=t not in p
            assert rank_columns(columns)==len(w)
            jac+=len(w)
            # The high-radix encoding preserves every relevant finite additive relation.
            qsites=rng.sample(universe,k)
            nums=[rng.randrange(1,10) for _ in qsites]
            q={x:Q(a,sum(nums)) for x,a in zip(qsites,nums)}
            def emb(x): return sum(v*23**j for j,v in enumerate(x))
            po={(emb(x),):v for x,v in p.items()}
            qo={(emb(x),):v for x,v in q.items()}
            assert tv(b,triples(q,q,q))==tv(triples(po,po,po),triples(qo,qo,qo))
            assert transfer(p,q)==transfer(po,qo)
            assert transfer(p,q,-1)==transfer(po,qo,-1)
            embedded+=1

two=0
for i,j in combinations(range(17),2):
    t,u=Q(i,256),Q(j,256)
    p={(0,):Q(1,2)+t,(1,):Q(1,2)-t}
    q={(0,):Q(1,2)+u,(1,):Q(1,2)-u}
    b,c=triples(p,p,p),triples(q,q,q)
    assert tv(half(linear(b,inv(b))),half(linear(c,inv(c))))==3*(u*u-t*t)
    assert min(transfer(p,q),transfer(p,q,-1))==u-t
    assert transfer(p,p,-1)==2*t
    two+=1

print("exact sparse triple identities / derivative columns / zero-base slots / encoded type replays:",tests,jac,holes,embedded)
print("two-site exact stratified comparisons:",two)
