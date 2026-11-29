#!/usr/bin/env python3
"""Exact rooted-cover coefficients and finite weighted safe-envelope checks."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random

assert __debug__

def series(m,K):
    u=[0]*(K+1)
    def mul(A,B):
        C=[0]*(K+1)
        for i,a in enumerate(A):
            for j,b in enumerate(B[:K+1-i]):
                C[i+j]+=a*b
        return C
    def power(q,n):
        a=[1]+[0]*K
        for _ in range(n):a=mul(a,q)
        return a
    for _ in range(K+1):
        v=u.copy();v[0]+=1
        u=[0]+power(v,m)[:-1]
    u[0]+=1
    return power(u,m+1)

def bound(D,k):
    if k==0:return 1
    return D*comb((D-1)*(k+1),k-1)//k

for D in range(3,11):
    assert series(D-1,15)==[bound(D,k) for k in range(16)]
for D in list(range(3,50))+[81,173,389]:
    m=D-1
    rh=Q((m-1)**(m-1),m**m)
    # Integer squared check avoids an approximate radical.
    for k in range(1,45):
        a=bound(D,k)*rh**k
        assert a*a*k*k*(k+1) <= 144
    partial=sum(bound(D,k)*rh**k for k in range(45))
    assert partial < Q(m,m-1)**(m+1) <= 8
print("120 formal tree coefficients, 2200 scaled-coefficient inequalities")

def conn(G,S):
    left=set(S)-{0}
    stack=[0]
    while stack:
        for v in G[stack.pop()]&left:
            left.remove(v)
            stack.append(v)
    return not left

rng=Random(253632991)
tested=weighted=0
for _ in range(300):
    n=rng.randrange(3,11)
    G=[set() for i in range(n)]
    for i,j in combinations(range(n),2):
        if rng.randrange(4)==0: G[i].add(j);G[j].add(i)
    D=max(3,max(map(len,G))); m=D-1
    rh=Q((m-1)**(m-1),m**m)
    w=[Q(rng.randint(0,6),12)*rh for i in range(n)]
    t=Q(2)
    # Explicit constant messages give a valid guaranteed envelope here.
    T={(i,j):Q(1,m-1) for i in range(n) for j in G[i]}
    B=Q(1)
    for i in G[0]:B*=1+T[0,i]
    for (i,j),a in T.items():
        b=t*w[j]
        for z in G[j]-{i}:b*=1+T[j,z]
        assert a>=b
    mass=Q(0)
    for k in range(n):
        s=0
        for ids in combinations(range(1,n),k):
            if conn(G,(0,)+ids):
                s+=1
                a=Q(1)
                for v in ids:a*=t*w[v]
                mass+=a
                weighted+=1
        assert s<=bound(D,k)
        tested+=1
    assert mass <= B
print(tested,"graph layers,",weighted,"connected weighted configurations")

# Explicit unequal-weight envelope for an unbounded-degree star, including
# exact child messages and the root product (no uniform D criterion).
for n in (11,31,71):
    t=Q(3,2)
    w=[Q((i%3)+1,9*n) for i in range(1,n)]
    mass=[Q(1)]+[Q(0)]*(n-1)
    B=Q(1)
    for a in w:
        B*=1+t*a
        for k in reversed(range(1,n)):mass[k]+=t*a*mass[k-1]
    assert sum(mass)==B
    assert B<2

for bias in [Q(1,11),Q(1,4),Q(1,2),Q(4,5)]:
    for k in range(1,40,2):
        p=(1-bias)/2
        error=sum(comb(k,i)*p**i*(1-p)**(k-i) for i in range(k//2+1,k+1))
        assert error>=Q(1,4)*(1-bias*bias)**k
print("three uneven star envelopes, 80 exact majority likelihood inequalities PASS")
