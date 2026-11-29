#!/usr/bin/env python3
"""Exact word-gap identities, blow-ups, and simplex-cell volumes."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial
from random import Random

def word(g,n):
    w=[1]
    for d in g:w.extend([0]*(d-1)+[1])
    return tuple(w+[0]*(n-len(w)))

def gaps(w):
    P=[j for j,x in enumerate(w) if x]
    return tuple(y-x for x,y in zip(P,P[1:]))

def word_hit(g,h,n):
    u,v=word(g,n),word(h,n)
    return any(u[-r:]==v[:r] for r in range(1,n))

def gap_hit(g,h,n):
    for i in range(1,len(g)+1):
        t=g[i:]; k=len(t)
        if h[:k]==t and (len(h)==k or len(h)>k and sum(g)+h[k]>=n):
            return True
    return False

def code_ok(C,n):
    W=[word(g,n) for g in C]
    return all({w[:r] for w in W}.isdisjoint(w[-r:] for w in W) for r in range(1,n))

def readout(n):
    return [gaps((1,)+w+(0,)) for w in product((0,1),repeat=n-2)]

tests=0
for n in range(2,10):
    T=readout(n)
    for g,h in product(T,repeat=2):
        assert word_hit(g,h,n)==gap_hit(g,h,n)
        tests+=1
print(f"Exact directed literal and gap conflict comparisons: {tests}")

rng=Random(57219)
blow=reverse=0
for n in range(4,10):
    candidates=readout(n)
    for _ in range(4):
        rng.shuffle(candidates)
        C=[]
        for g in candidates:
            if sum(g)>n-2 or len(g)>4:continue
            if not word_hit(g,g,n) and not any(word_hit(g,h,n) or word_hit(h,g,n) for h in C):
                C.append(g)
        for m in (n+3,2*n,3*n):
            D=[u for g in C for u in product(*(range((j-1)*m//n+1,j*m//n+1) for j in g))]
            assert len(D)==len(set(D)) and code_ok(D,m)
            if m%n==0:
                for c in (Q(0),Q(3,2),Q(4)):
                    assert sum((c/m)**len(g) for g in D)==sum((c/n)**len(g) for g in C)
            blow+=1
        # Obtain a grid code from shared rational representatives selected
        # once per gap label of the NEW grid, using a continuum union of
        # cells associated with C. The integer tests never invoke gap_hit.
        for m in (n-1,n,n+2):
            Cset=set(C)
            z={j:Q(8*j+rng.randint(1,7),8*m) for j in range(1,m)}
            D=[]
            for u in readout(m):
                if len(set(u))<len(u):continue
                t=tuple(-(-x.numerator*n//x.denominator) for x in (z[j] for j in u))
                if t in Cset:D.append(u)
            assert code_ok(D,m)
            reverse+=1
print(f"Outward integer blow-ups / common-representative reverse samples: {blow} / {reverse}")

# Irwin-Hall inclusion-exclusion computes the recovered simplex volume
# exactly, even for grid cells which straddle the plane sum(x)=1.
shell=cells=0
for n in (3,4,5,6,7,9,12,15,21,31):
    for k in range(1,6):
        kept=Q(0)
        for g in combinations(range(1,n),k):
            S=sum(g)
            if S>n-2:continue
            kept+=Q(sum((-1)**i*comb(k,i)*max(0,n-S-i)**k for i in range(k+1)),n**k)
            cells+=1
        v=Q(1,factorial(k))
        assert 0<=v-kept<=Q(k**3+k,n*factorial(k))
        shell+=1
print(f"Exact simplex-grid loss panels / retained unordered cells: {shell} / {cells}")
