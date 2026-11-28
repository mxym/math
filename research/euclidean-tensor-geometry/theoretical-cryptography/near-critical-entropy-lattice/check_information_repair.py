#!/usr/bin/env python3
"""Finite conditional-information and support-repair checks; rational log intervals."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random

def lseries(y,n):
    z=(y-1)/(y+1)
    val=F(0)
    a=z
    for j in range(n):
        val+=a/(2*j+1)
        a*=z*z
    return 2*val

@lru_cache(None)
def log_bounds(x):
    y=F(x)
    e=0
    while y<1:
        y*=2
        e-=1
    while y>2:
        y/=2
        e+=1
    n=21
    v=lseries(y,n)+e*lseries(F(2),n)
    tail=F(abs(e)+1,3**(2*n))
    return v-tail,v+tail

def info(p,i,j):
    left,right,matrix=defaultdict(F),defaultdict(F),defaultdict(F)
    for xy,w in p.items():
        x,y=xy
        values=x,y,y-x
        a,b=values[i],values[j]
        left[a]+=w; right[b]+=w; matrix[a,b]+=w
    low=high=F(0)
    for (a,b),w in matrix.items():
        l,h=log_bounds(w/(left[a]*right[b]))
        low+=w*l
        high+=w*h
    return low,high

rng=Random(8118)
diamonds=0
for trial in range(58):
    raw={(i,j):rng.randrange(0,8)
         for i,j in product(range(2+trial%3),range(2+trial%2))}
    raw={x:a for x,a in raw.items() if a}
    if len(raw)<2:
        continue
    w=sum(raw.values())
    p={x:F(y,w) for x,y in raw.items()}
    delta=min(p.values())
    assert max(info(p,i,j)[0] for i,j in ((0,1),(0,2),(1,2)))>=delta/32
    diamonds+=1

# Rare fixed-shape diamond and a sparse triangle in one class have distinct orders.
fixtures=0
for k in range(4,19):
    t=F(1,2**k)
    p={(0,0):1-2*t,(0,1):t,(1,0):t}
    low,high=info(p,0,1)
    assert t*t*F(9,10)<low<=high<t*t*F(11,10)
    assert low>=t*t
    ul,uh=info({x:F(1,3) for x in p},0,1)
    assert F(1,10)*t < ul*3*t<=uh*3*t<t
    assert t*t==(p[0,1]*p[1,0])
    fixtures+=1

def marg(p,y,I):
    return sum(w for x,w in p.items() if all(x[i]==y[i] for i in I))
def repair(p,parents):
    domain=list(product((0,1),repeat=len(parents)))
    tables={}
    for y in domain:
        for i,A in enumerate(parents):
            d=marg(p,y,A)
            tables[i,tuple(y[j] for j in sorted(A)),y[i]]=(
                marg(p,y,A|{i})/d if d else F(y[i]==0))
    q={}
    for y in domain:
        m=F(1)
        for i,A in enumerate(parents):
            m*=tables[i,tuple(y[j] for j in sorted(A)),y[i]]
        if m:q[y]=m
    assert sum(q.values())==1
    return q,domain

repaired=rectangles=preserved=added=0
for k in range(22):
    m=3+k%2
    J=frozenset(range(m))
    parent=[set() for _ in J]
    for i in J:
        for j in range(i):
            if rng.randrange(2)==0:
                parent[i].update({j}|parent[j])
    domain=list(product((0,1),repeat=m))
    if k%2:
        # Poset-compatible deterministic rows, then perturb all supported weights.
        banned=[(i,min(parent[i])) for i in J if parent[i] and rng.randrange(2)]
        keep=[y for y in domain if all(y[i]==0 or y[j]==1 for i,j in banned)]
    else:
        keep=[y for y in domain if rng.randrange(5)] or [domain[0]]
    raw={y:rng.randrange(1,9) for y in keep}
    p={y:F(w,sum(raw.values())) for y,w in raw.items()}
    q,domain=repair(p,parent)
    assert set(p)<=set(q)
    if k%2:
        assert set(p)==set(q)
        preserved+=1
    elif set(q)>set(p):
        low=sum(w*log_bounds(w/q[y])[0] for y,w in p.items())
        assert low>=1-sum(q[y] for y in p)
        added+=1
    for y,w in p.items():
        mratio=F(1)
        for i,A in enumerate(parent):
            full=set(range(i))
            mratio*=(marg(p,y,full|{i})*marg(p,y,A)
                     /(marg(p,y,full)*marg(p,y,A|{i})))
        assert mratio==w/q[y]
    upp=[frozenset(i for i in J if b>>i&1) for b in range(1<<len(J))]
    upp=[A for A in upp if all(parent[i]<=A for i in A)]
    for A,B in product(upp,repeat=2):
        for y in domain:
            assert marg(q,y,A&B)*marg(q,y,A|B)==marg(q,y,A)*marg(q,y,B)
            rectangles+=1
    repaired+=1
print("diamond tables / scale fixtures; repairs / exact squares / preserved / enlarged:",
      diamonds,fixtures,repaired,rectangles,preserved,added)
