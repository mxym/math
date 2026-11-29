#!/usr/bin/env python3
"""Small supplied code-tensor widths, conditional collisions, and heat quasi-periods."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import prod, pi, exp
from cmath import exp as cexp
from random import Random

rng=Random(168923)


def tree(n):
    v=n
    E=[(v,i) for i in range(3)]
    for j in range(3,n):
        a,b=E.pop(rng.randrange(len(E)))
        v+=1
        E.extend(((a,v),(b,v),(j,v)))
    return E


def add(x,y,q):
    return tuple((a+b)%q for a,b in zip(x,y))


def code(gens,q,n):
    C={(0,)*n}
    for u in gens:
        C={add(x,tuple(t*k%q for k in u),q) for x in C for t in range(q)}
    return sorted(C)


def width_dp(C,q,n,E):
    G=defaultdict(list)
    for u,v in E:
        G[u].append(v)
        G[v].append(u)
    def leaves(u,p):
        if u<n:
            return {u}
        return set().union(*(leaves(w,u) for w in G[u] if w!=p))
    def short(S):
        return [x for x in C if all(x[j]==0 for j in range(n) if j not in S)]
    state={}
    links=0
    for u,v in E:
        S=leaves(u,v)
        sub=[add(a,b,q) for a in short(S) for b in short(set(range(n))-S)]
        mp={}
        for x in C:
            if x not in mp:
                for y in sub:
                    mp[add(x,y,q)]=x
        assert len(set(mp.values()))*len(sub)==len(C)
        state[frozenset((u,v))]=mp
    weights=[[rng.randrange(0,6) for k in range(q)] for j in range(n)]
    def dp(u,p):
        nonlocal links
        kids=[v for v in G[u] if v!=p]
        keys=[state[frozenset((u,v))] for v in kids]
        if p>=0:
            m=state[frozenset((u,p))]
        out=defaultdict(int)
        if u<n:
            pairs={(x[u],m[x]) for x in C}
            assert len(pairs)==len({x[u] for x in C})
            for k,v in pairs:
                out[v]+=weights[u][k]
        else:
            child=[dp(v,u) for v in kids]
            allowed={tuple(K[x] for K in keys)+(m[x] if p>=0 else 0,) for x in C}
            parts=[leaves(v,u) for v in G[u]]
            s=[short(T) for T in parts]
            assert len(allowed)*prod(map(len,s))==len(C)
            for tup in allowed:
                out[tup[-1]]+=prod(F0[k0] for F0,k0 in zip(child,tup[:-1]))
            if len(C)<=64:
                x=rng.choice(C)
                rectangle={add(add(add(x,a,q),b,q),c,q) for a,b,c in product(*s)}
                assert len(rectangle)==prod(map(len,s)) and rectangle<=set(C)
        links+=len(out)
        return out
    assert dp(n,-1)[0]==sum(prod(weights[j][a] for j,a in enumerate(w)) for w in C)
    return links

tests,states=0,0
for n,q,k in ((3,2,2),(4,2,3),(6,2,3),(7,3,3),(6,5,2),(5,4,3),(5,6,2)):
    for _ in range(18):
        gens=[tuple(rng.randrange(q) for i in range(n)) for j in range(k)]
        C=code(gens,q,n)
        for j in range(2):
            states+=width_dp(C,q,n,tree(n))
            tests+=1
print('PASS exact state gluing, local rectangles, and sum-products:',tests,states)


def line_reps(q,ell):
    for j in range(ell):
        yield from ((0,)*j+(1,)+u for u in product(range(q),repeat=ell-1-j))


def coset(a,v,q):
    if v is None:
        return a
    j=v.index(1)
    return tuple((a[i]-a[j]*v[i])%q for i in range(len(v)) if i!=j)


events=0
for q,ell,g in ((2,2,3),(3,2,3),(3,3,2),(5,2,2)):
    verts=list(product(tuple(product(range(q),repeat=ell)),repeat=g))
    lines=list(line_reps(q,ell))
    c=F(1-F(1,q),1-F(1,q**ell))
    w=F(q**(ell-1),c)-1
    for mask in range(1<<g):
        D={i for i in range(g) if mask>>i&1}
        B=[i for i in range(g) if i not in D]
        j=len(D)
        assert q**(ell*j)*c**len(B)*sum(w**len(T)*F(1,q**(ell*(j+len(T))))
                     for r in range(len(B)+1) for T in combinations(B,r))==1
        weights=[rng.randrange(0,9) for _ in verts]
        val=0
        for pick in product(lines,repeat=len(B)):
            vs=dict(zip(B,pick))
            out=defaultdict(int)
            for a,p in zip(verts,weights):
                out[tuple(coset(v,vs.get(i),q) for i,v in enumerate(a))]+=p
            val+=sum(v*v for v in out.values())
        expected=F(q**((ell-1)*g+j)*val,len(lines)**len(B))
        rhs=F(0)
        for r in range(len(B)+1):
            for T in combinations(B,r):
                Z=sorted(D|set(T))
                acc=defaultdict(int)
                for a,p in zip(verts,weights):
                    acc[tuple(a[i] for i in Z)]+=p
                rhs+=q**(ell*j)*c**len(B)*w**r*sum(a*a for a in acc.values())
                events+=1
        assert expected==rhs
print('PASS conditioned arbitrary-defect CRT collision terms:',events)


def heat(t,z):
    return sum(cexp(-t*k*k+2j*pi*k*z) for k in range(-100,101))


checks=0
for q in (2,3,5,7):
    for t in (.05,.17,.31,.8):
        for a in range(q):
            for m in (q,-q,2*q):
                scaled=heat(t,1j*t*m/pi-a/q)*exp(-t*m*m)
                assert abs(scaled-heat(t,-a/q))<2e-12
                checks+=1
print('PASS complex heat table common quasi-period:',checks)
