#!/usr/bin/env python3
"""Exact Bernoulli marker counts with independent word-automaton checks."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb

def marker_dict(case,k,s,m):
    if case==1:
        return [(1,)*k+(0,)*(m-k)]
    return [(1,)+(0,)*(j-1)+(1,)+(0,)*(m-j-1) for j in range(1,s+1)]

def select(n,p):
    b=1-p
    if n*p*p>=1:
        k=2
        while n*p**(k+1)>=1:k+=1
        mass=n*p**k
        z=1
        while mass*b**z>1:z+=1
        return 1,k,0,k+z
    v=1/(n*p*p); s=-(-v.numerator//v.denominator)
    d=2*s
    mass=n*s*p*p*b**d
    while mass>1: d+=1; mass*=b
    return 2,0,s,d+2

def atom(w,p):
    i=sum(w)
    return p**i*(1-p)**(len(w)-i)

def suffix_free(M):
    m=len(M[0])
    return all({w[:r] for w in M}.isdisjoint({w[-r:] for w in M}) for r in range(1,m))

def ie(N,m,a):
    return sum(((-a)**j*comb(N-(j-1)*(m-1),j) for j in range(N+1)
                if N-(j-1)*(m-1)>=j),Q(0))

def automaton(n,M,p):
    m=len(M[0]); M=set(M)
    pref={w[:r] for w in M for r in range(m)}
    table={}
    for u,c in product(pref,(0,1)):
        w=u+(c,)
        table[u,c]=None if w in M else next(w[i:] for i in range(len(w)+1) if w[i:] in pref)
    # Integer weights at denominator p.denominator.
    one=p.numerator; zero=p.denominator-one
    v={():sum(one**sum(w)*zero**(m-sum(w)) for w in M)}
    for i in range(m,n):
        nxt=defaultdict(int)
        for u,old in v.items():
            for c in ((0,) if i==n-1 else (0,1)):
                t=table[u,c]
                if t is not None and (i!=n-1 or not t):
                    nxt[t]+=old*(one if c else zero)
        v=nxt
    return Q(sum(v.values()),p.denominator**n)

# Check weighted exact counts against full binary words on hand-size cases,
# including both marker shapes, then test the avoidance sandwich.
words=small=0
for M in ([(1,1,0)],[(1,1,0,0)],[(1,0,1,0,0,0),(1,1,0,0,0,0)]):
    m=len(M[0])
    for n in range(2*m+1,2*m+3):
        guards={r:{w[:r] for w in M} for r in range(1,m)}
        C=[]
        for w in product((0,1),repeat=n):
            if w[:m] not in M or w[-1]:continue
            if any(w[i:i+m] in M for i in range(1,n-m+1)):continue
            if any(w[-r:] in guards[r] for r in range(1,m)):continue
            C.append(w)
        assert suffix_free(C) and suffix_free(M)
        for p in (Q(1,9),Q(1,4),Q(2,5)):
            code=sum((atom(w,p) for w in C),Q(0))
            assert code==automaton(n,M,p)
            a=sum((atom(w,p) for w in M),Q(0))
            U=a*(1-p)*ie(n-2*m,m,a)
            loss=a*(a+sum((atom(w,p) for r in guards for w in guards[r]),Q(0)))
            assert U-loss<=code<=U
            small+=1
        words+=2**n
print(f"Brute weighted prefixes / finite weighted sandwich panels: {words} / {small}")

# Verify both parameter branches and guard estimates exactly. No logarithm,
# Poisson-tail calculation, or floating point is used to select exponents.
counts=[0,0]; guards=0
for t in (8,11,16,25,38,57,80,117):
    p=Q(1,t); b=1-p
    for n in sorted({t*t//4,t*t//2,t*t-1,t*t,t*t+1,2*t*t,3*t*t//2}):
        case,k,s,m=select(n,p); M=marker_dict(case,k,s,m)
        mass=sum((atom(w,p) for w in M),Q(0))
        assert n*mass<=1 and suffix_free(M)
        hist=[sum((atom(v,p) for v in {w[:r] for w in M}),Q(0)) for r in range(1,m)]
        if case==1:
            assert n*mass>=1-p
            assert sum(hist[k:])<=m*p**k
        else:
            assert n*mass>=min(1-p,b**(2*s))
            assert sum(hist[:s])<=s*p and sum(hist[s:])<=m*s*p*p
        counts[case-1]+=1; guards+=len(hist)
print(f"Sparse tuning branch panels / partial-prefix probabilities: {counts} / {guards}")
