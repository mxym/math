#!/usr/bin/env python3
"""Small complete conflict graphs and independent gap predicates."""
from fractions import Fraction
from functools import lru_cache
from itertools import product

def bad(u,v):
    return any(u[:r]==v[-r:] or v[:r]==u[-r:] for r in range(1,len(u)))

def gaps(w):
    pos=[j for j,x in enumerate(w) if x]
    return tuple(v-u for u,v in zip(pos,pos[1:]))

def proper_suffix(a,b):
    return len(a)<len(b) and all(x==y for x,y in zip(reversed(a),reversed(b)))

def actual_best(words,tau):
    n=len(words); adj=[]
    for i,u in enumerate(words):
        adj.append(sum(1<<j for j,v in enumerate(words) if j!=i and bad(u,v)))
    val=[tau**(sum(w)-1) for w in words]
    @lru_cache(None)
    def search(V):
        if not V:return Fraction(0)
        ids=[i for i in range(n) if V>>i&1]
        j=max(ids,key=lambda j:(V&adj[j]).bit_count())
        rest=V^(1<<j)
        if not V&adj[j]:return val[j]+search(rest)
        return max(search(rest),val[j]+search(rest&~adj[j]))
    return search((1<<n)-1)

def recursive_bound(n,H,tau):
    B=n-H-1; V=[Fraction(0)]
    for k in range(1,B+1):
        V.append(tau*sum((max(1,V[k-g]) if g<=H else V[k-g]) for g in range(1,k+1)))
    return V[B]

pairs=exact=above=0
for n in range(3,10):
    words=[(1,)+u+(0,) for u in product((0,1),repeat=n-2)]
    valid=[u for u in words if not bad(u,u)]
    Hmax=(n-1)//2
    for H in range((n-1+1)//2,n-1):
        B=n-H-1
        bal=[u for u in words if sum(gaps(u))<=B]
        for u in bal:
            for v in bal:
                assert bad(u,v)==(proper_suffix(gaps(u),gaps(v)) or proper_suffix(gaps(v),gaps(u)))
                pairs+=1
    for tau in sorted({Fraction(1,2*Hmax),Fraction(1,Hmax),Fraction(3,2*Hmax),Fraction(1,1)}):
        a=actual_best(valid,tau)
        upper=max([Fraction(1)]+[recursive_bound(n,H,tau) for H in range(1,n-1)])
        lower=max(Fraction(1),recursive_bound(n,(n-1+1)//2,tau))
        assert lower<=a<=upper
        if tau<=Fraction(1,Hmax): assert a==1
        if tau>Fraction(1,Hmax): assert a>1; above+=1
        exact+=1
print(f"Complete weighted conflict-graph optimizations / above-threshold / balanced pair equations: {exact} / {above} / {pairs}")
