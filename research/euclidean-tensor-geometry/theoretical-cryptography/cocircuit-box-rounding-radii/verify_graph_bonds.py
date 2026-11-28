#!/usr/bin/env python3
"""Independent graph-route and integer rounding checks for the bond formula."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor
from random import Random


def route(E,n,s,t,shore):
    queue = [(s,[])]
    seen={s}
    for u,path in queue:
        if u==t:
            return path
        for i,(a,b) in enumerate(E):
            if a==u and b in shore and b not in seen:
                queue.append((b,path+[(i,1)])); seen.add(b)
            if b==u and a in shore and a not in seen:
                queue.append((a,path+[(i,-1)])); seen.add(a)
    return None


def connected(E,n,S):
    return bool(S) and all(route(E,n,min(S),v,S) is not None for v in S)


def balance(E,n,z):
    b=[0]*n
    for (u,v),x in zip(E,z):
        b[u]+=x
        b[v]-=x
    return b


def choose_round(E,n,x,r):
    for z in product(*[range(ceil(v-r),floor(v+r)+1) for v in x]):
        if not any(balance(E,n,z)):
            return z
    return None


def bonds(E,n):
    V=set(range(n))
    for k in range(1,n):
        for a in combinations(range(n),k):
            S=set(a)
            if 0 not in S:
                continue
            T=V-S
            if connected(E,n,S) and connected(E,n,T):
                yield S,T,[(i,1 if s in S else -1)
                   for i,(s,t) in enumerate(E) if (s in S)!=(t in S)]


def worst_point(E,n,S,T,C):
    q=len(C)
    x=[F(0)]*len(E)
    for j,(i,s) in enumerate(C):
        x[i]=s*(F(1,q)-(1 if j==0 else 0))
    b=balance(E,n,x)
    for T0 in (S,T):
        root=min(T0)
        assert not sum(b[i] for i in T0)
        for i in T0-{root}:
            rr=route(E,n,root,i,T0)
            assert rr is not None
            for j,sgn in rr:
                x[j]+=sgn*b[i]
    assert not any(balance(E,n,x))
    return x


def fundamental(E,n):
    bas=[]
    span=[]
    V=set(range(n))
    for i,(s,t) in enumerate(E):
        rr=route(span,n,t,s,V)
        if rr is None:
            span.append((s,t))
            continue
        w=[0]*len(E)
        w[i]=1
        for j,sgn in rr:
            w[E.index(span[j])]=sgn
        assert not any(balance(E,n,w))
        bas.append(w)
    return bas


def main():
    rng=Random(1026)
    probes=panels=sharp=0
    for n in range(2,5):
        E0=list(combinations(range(n),2))
        for code in product((0,1),repeat=len(E0)):
            E=[e for e,z in zip(E0,code) if z]
            if not connected(E,n,set(range(n))):
                continue
            panels+=1
            S,T,C=max(bonds(E,n),key=lambda b: len(b[2]))
            r=1-F(1,len(C))
            bas=fundamental(E,n)
            assert len(bas)==len(E)-n+1
            for j in range(11):
                cs=[F(rng.randrange(-9,10),rng.randrange(1,11)) for v in bas]
                x=[sum(u*w[i] for u,w in zip(cs,bas)) for i in range(len(E))]
                assert choose_round(E,n,x,r) is not None
                probes+=1
            if r:
                x=worst_point(E,n,S,T,C)
                assert choose_round(E,n,x,r) is not None
                assert choose_round(E,n,x,r*F(99,100)) is None
                sharp+=1
    E=[(0,1),(1,2),(2,3),(0,3)]
    assert max(len(C) for S,T,C in bonds(E,4))==2
    assert sum((a in {0,2})!=(b in {0,2}) for a,b in E)==4
    print('{} connected graphic panels; {} integer roundings; {} largest-bond witnesses PASS'
          .format(panels,probes,sharp))


if __name__=='__main__':
    main()
