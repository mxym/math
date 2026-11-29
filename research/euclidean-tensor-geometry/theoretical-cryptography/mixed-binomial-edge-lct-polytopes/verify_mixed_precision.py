#!/usr/bin/env python3
"""Exhaustive raw minors at different lengths (all row pairs, independent rings)."""
from collections import Counter
from itertools import combinations, product


def ring(q, L, kind):
    N = q**L
    if kind == "mixed":
        return N,lambda a,b:a*b % N,lambda a:a%N,lambda a,b:(a-b)%N
    if kind == "ramified":
        assert (q,L)==(2,3)
        # Z/4[pi]/(pi^2-2, 2*pi), a = constant + 4*linear.
        def mul(a,b):
            c,d=a%4,a//4
            e,f=b%4,b//4
            return (c*e+2*d*f)%4 + 4*((c*f+d*e)%2)
        def subtract(a,b):
            return (a-b)%4 + 4*((a//4-b//4)%2)
        def val(a):
            return min(0 if a%2 else 2 if a%4 else 3,1 if a//4 else 3)
        return N,mul,val,subtract
    def add_difference(a,b):
        return sum((a//q**i-b//q**i)%q*q**i for i in range(L))
    def mul(a,b):
        z=[0]*L
        for i in range(L):
            for j in range(L-i):
                z[i+j]+=(a//q**i%q)*(b//q**j%q)
        return sum(t%q*q**i for i,t in enumerate(z))
    return N,mul,lambda a:a,add_difference


def valuation_from_int(q,L,y):
    for j in range(L):
        if y % q**(j+1):
            return j
    return L


def profile_count(m,n,L,q,edges,b,a):
    d=tuple(L-v for v in a)
    s=sum(t>0 for t in d)
    sizes=[]
    for level in range(1,L+1):
        blocks=[{v} for v in range(n) if d[v]>=level]
        for (u,v),be in zip(edges,b):
            if be-a[u]-a[v]>=level:
                A=next(block for block in blocks if u in block)
                B=next(block for block in blocks if v in block)
                if A is not B:
                    A.update(B)
                    blocks.remove(B)
        sizes.append(len(blocks))
    return ((q-1)**s * sum(q**j for j in range(m))**sizes[0]
            * q**(sum(d)-s+(m-1)*sum(sizes[1:])))


def panel(q,L,m,n,kind):
    N,mul,proto,sub=ring(q,L,kind)
    P=[[mul(a,b) for b in range(N)] for a in range(N)]
    S=[[sub(a,b) for b in range(N)] for a in range(N)]
    if kind=="ramified":
        v=[proto(a) for a in range(N)]
    else:
        v=[valuation_from_int(q,L,proto(a)) for a in range(N)]
    C=list(product(range(N),repeat=m))
    a0=[min(v[z] for z in c) for c in C]
    minors=tuple(combinations(range(m),2))
    edges=tuple(combinations(range(n),2))
    val=[
        bytes(min(v[S[P[u[i]][w[j]]][P[u[j]][w[i]]]] for i,j in minors) for w in C)
        for u in C
    ]
    raw=Counter()
    for inds in product(range(len(C)),repeat=n):
        ts=tuple(val[inds[i]][inds[j]] for i,j in edges)
        aa=tuple(a0[ind] for ind in inds)
        raw[aa,ts]+=1
    profiles=0
    for b in product(range(L+1),repeat=len(edges)):
        got=Counter()
        for (aa,ts),f in raw.items():
            if all(x>=y for x,y in zip(ts,b)):
                got[aa]+=f
        expected={a:profile_count(m,n,L,q,edges,b,a) for a in product(range(L+1),repeat=n)}
        assert got==expected,(q,L,m,n,kind,b,got,expected)
        profiles+=len(expected)
    return (len(C)**n,(L+1)**len(edges),profiles)


panels=[(2,1,2,4,"equal"),(2,2,2,3,"mixed"),(2,2,3,3,"equal"),(2,2,3,3,"mixed"),
        (3,2,3,2,"equal"),(2,3,3,2,"ramified"),(2,2,4,2,"equal"),(3,1,3,3,"equal")]
# The q=3, depth-two, m=3 panel has 729^2 column pairs.
out=[panel(*p) for p in panels]
print("chain rings and mixed depths:",len(panels),"panels;",sum(x[0] for x in out),
      "raw tuples;",sum(x[1] for x in out),"depth vectors;",sum(x[2] for x in out),"strata")
print("genuinely ramified panel:",*out[5])
