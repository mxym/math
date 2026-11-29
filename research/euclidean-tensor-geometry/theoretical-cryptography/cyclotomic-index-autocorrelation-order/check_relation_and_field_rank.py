#!/usr/bin/env python3
"""Exact checks of short integral relations and the first-visible rank examples."""
from collections import deque
from itertools import combinations,product
from math import gcd,lcm,prod
from random import Random

def width_steps(m,C):
    d=[-1]*m; d[0]=0; q=deque([0])
    while q:
        a=q.popleft()
        for b in C:
            c=(a+b)%m
            if d[c]<0: d[c]=d[a]+1; q.append(c)
    assert min(d)>=0
    return d
def index(rows,n):
    ts={}
    for row in rows:
        a=list(row)
        for j in range(n):
            if not a[j]: continue
            if j not in ts:
                ts[j]=a if a[j]>0 else [-v for v in a]
                break
            b=ts[j]
            while a[j]:
                q=a[j]//b[j]
                a=[x-q*y for x,y in zip(a,b)]
                if a[j]:
                    a,b=b,a
                    ts[j]=b
    return prod(ts[j][j] for j in range(n)) if len(ts)==n else None

def fixture(mods,H,preS):
    zero=(0,)*len(mods)
    def add(a,b): return tuple((x+y)%m for x,y,m in zip(a,b,mods))
    def times(a,k): return tuple(k*x%m for x,m in zip(a,mods))
    def fsum(x):
        a=zero
        for v in x: a=add(a,v)
        return a
    def order(a): return lcm(*(m//gcd(v,m) for m,v in zip(mods,a)))
    m=lcm(*mods)
    S=sorted({zero}|{times(a,h) for a in preS for h in H})
    Ix={a:i for i,a in enumerate(S)}
    w=max(width_steps(m,H)); k=max(2*w+1,(len(mods)+1)*w)
    rows=[]
    def emit(terms):
        assert len(terms)<=k and fsum(terms)==zero
        row=[0]*len(S)
        for a in terms: row[Ix[a]]+=1
        rows.append(row)
    def neg(seq): return tuple(times(a,-1) for a in seq)
    reps={}
    for a in S:
        emit([a,times(a,-1)])
        steps={times(a,t) for t in H}
        ds={zero:()}; q=deque([zero])
        while q:
            v=q.popleft()
            for b in steps:
                z=add(v,b)
                if z not in ds: ds[z]=ds[v]+(b,); q.append(z)
        assert len(ds)==order(a) and max(map(len,ds.values()))<=w
        for v,b in product(ds,steps):
            emit(ds[v]+(b,)+neg(ds[add(v,b)]))
        reps[a]=ds
    emit([zero])
    primes=[p for p in range(2,m+1) if m%p==0 and all(p%j for j in range(2,p) if j*j<=p)]
    img_size=1; compos=0
    for p in primes:
        g=m
        while g%p==0: g//=p
        pp=m//g; e=(g*pow(g,-1,pp))%m
        def enum(B):
            P=[times(a,e) for a in B]
            return ((fsum(times(v,c) for v,c in zip(P,cs)),cs)
                    for cs in product(*(range(order(a)) for a in P)))
        bound=len({y for y,_ in enum(S)}) if len(S)<=5 else None
        R={zero}; P={times(a,e) for a in S}; q=deque([zero])
        while q:
            a=q.popleft()
            for b in P:
                y=add(a,b)
                if y not in R: R.add(y); q.append(y)
        if bound is not None: assert len(R)==bound
        img_size*=len(R)
        B=next(B for j in range(len(mods)+1) for B in combinations(S,j)
                         if len({y for y,_ in enum(B)})==len(R))
        known={}
        for y,cs in enum(B):
            if y not in known: known[y]=cs; continue
            emit(sum((reps[a][times(a,e*(c-d))]
                      for a,c,d in zip(B,cs,known[y])),()))
            compos+=1
        for a in S:
            y=times(a,e)
            word=sum((reps[b][times(b,e*c)]
                      for b,c in zip(B,known[y])),())
            emit(word+neg(reps[a][y]))
    assert index(rows,len(S))==img_size
    return len(rows),compos

r=Random(1758); fixtures=rows=relations=0
for mods in ((5,),(8,),(30,),(3,9),(2,6),(4,12),(3,3,6)):
    m=lcm(*mods); units=[v for v in range(m) if gcd(v,m)==1]
    A=list(product(*(range(a) for a in mods)))
    for j in range(5):
        H={1,-1%m}
        if j%2:
            u=r.choice(units)
            while True:
                nxt=H|{x*u%m for x in H}
                if nxt==H: break
                H=nxt
        S=r.sample(A,min(len(A),j+1))
        re,c=fixture(mods,H,S); fixtures+=1;rows+=re;relations+=c
re,c=fixture((30,),{a for a in range(30) if gcd(a,30)==1},[(6,),(10,),(15,)])
fixtures+=1;rows+=re;relations+=c

def detect_original(m,H,M,ell,r):
    V=M%m; sc=[(a,0) for a in H]
    steps=[]
    for i in range(r):
        steps.extend((tuple(a if j==i else 0 for j in range(r)),0) for a,_ in sc)
    steps.extend([((V,)*r,1),(((-V)%m,)*r,ell-1)])
    root=((0,)*r,0); memo={root:0}; queue=deque([root])
    while queue:
        u,c=queue.popleft()
        depth=memo[u,c]
        if not any(u) and c: return depth
        for b,d in steps:
            v=tuple((x+y)%m for x,y in zip(u,b)); e=(c+d)%ell
            if (v,e) not in memo:
                memo[v,e]=depth+1; queue.append((v,e))
    raise AssertionError("twist not detected")

record=words=full=equiv=0
for M in (3,5,7,11,13,17,19,23,29,31,37,15,21,25,35,49,105):
    for ell in (2,3):
        if gcd(M,ell)>1: continue
        q=ell*M; m=q*M
        H={x for x in range(m) if x%q in (1,q-1)}
        D=width_steps(m,H)
        if ell==2: assert max(D)==M
        for h in H:
            j=1 if h%q==1 else -1
            for c in (-1,1):
                assert ((h*M*c)%m, h*c%ell)==((M*c*j)%m,c*j%ell)
                equiv+=1
        for r in (1,2,3,4,7,19,100,10000):
            costs=[min(a,q-a)+r*D[(-M*a)%m] for a in range(q) if a%ell]
            assert min(costs)==r*M+1
            words+=len(costs);record+=1
        if M in (3,5,7):
            for r in (1,2):
                assert detect_original(m,H,M,ell,r)==r*M+1
                full+=1
print("Galois-stable supports / verified integral relation rows / CRT relations:",fixtures,rows,relations)
print("field-rank first-visible panels / charged word competitors / full-state BFS / phase-equivariance:",record,words,full,equiv)
