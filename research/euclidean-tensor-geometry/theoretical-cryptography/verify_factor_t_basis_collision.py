#!/usr/bin/env python3
"""Exact random-diagonal bounds, complete small graph equality, and Pauli checks."""
from itertools import combinations, product
from fractions import Fraction as Q
from random import Random
from collections import Counter

if not __debug__:
    raise RuntimeError("Do not run with -O")

def pa(x): return x.bit_count()&1
def rank(V):
    P={}
    for v in V:
        while v:
            j=v.bit_length()
            if j in P:v^=P[j]
            else:P[j]=v;break
    return len(P)
def rows(n,E):
    A=[0]*n
    for i,j in E:A[i]^=1<<j;A[j]^=1<<i
    return A
def nullity(A,d):
    return len(A)-rank([a^((d>>i&1)<<i) for i,a in enumerate(A)])
def path(A):
    n=len(A)
    if n<2:return True
    ds=sorted((u&~(1<<i)).bit_count() for i,u in enumerate(A))
    if ds != [1,1]+[2]*(n-2):return False
    v={0}
    while True:
        w={j for i in v for j in range(n) if (A[i]>>j)&1}|v
        if w==v:return len(v)==n
        v=w
def min_prob(n):return Q(1,3)*(1-Q(-1,2)**n)
stats=[0,0,0,0]
for n in range(6):
    E=list(combinations(range(n),2))
    for a in range(1<<len(E)):
        A=rows(n,[e for i,e in enumerate(E) if a>>i&1])
        H=Counter(nullity(A,d) for d in range(1<<n))
        p=1-Q(H[0],1<<n);m=Q(sum(v*(1<<j) for j,v in H.items()),1<<n)
        assert p>=min_prob(n) and m>=1+min_prob(n)
        assert (m==1+min_prob(n)) == (p==min_prob(n)) == path(A)
        stats[0]+=1
for n in range(1,15):
    A=rows(n,[(i,i+1) for i in range(n-1)])
    H=Counter(nullity(A,d) for d in range(1<<n))
    assert set(H)<={0,1}
    assert Q(H[1],1<<n)==min_prob(n)
    stats[1]+=1

def random_diag(B,U,d):
    V=list(B)
    for i,u in enumerate(U):
        if d>>i&1:
            V=[v^(u if u>>j&1 else 0) for j,v in enumerate(V)]
    return V
def mat_vec(L,v):return sum(pa(a&v)<<i for i,a in enumerate(L))
rng=Random(3330385)
for j in range(150):
    n=1+rng.randrange(7);r=1+rng.randrange(n)
    U=[1<<i for i in range(r)]+[rng.randrange(1<<r) for _ in range(n-r)]
    B=rows(r,[v for v in combinations(range(r),2) if rng.getrandbits(1)])
    K=[w for w in range(1<<n) if mat_vec([sum(((u>>i)&1)<<j for j,u in enumerate(U))
                                          for i in range(r)],w)==0]
    by_pauli=Q(0)
    for a in range(1<<r):
        x=mat_vec(U,a)
        for z in K:
            z^=mat_vec(B,a)
            if z&~x==0:by_pauli+=Q(1,1<<x.bit_count())
    Udiag=Counter(r-rank(random_diag(B,U,d)) for d in range(1<<n))
    by_diag=Q(sum(v*(1<<k) for k,v in Udiag.items()),1<<n)
    assert by_pauli==by_diag>=1+min_prob(r)
    extra=U[r:]
    allowed=all(u.bit_count()<=1 or r==4 and u==15 for u in extra)
    assert (by_diag==1+min_prob(r))==(path(B) and allowed)
    stats[2]+=1
    if r>=2:
        den=5**n
        v=sum((1<<d.bit_count())*4**(n-d.bit_count())
              for d in range(1<<n) if rank(random_diag(B,U,d))<r)
        assert Q(v,den)>=Q(1,25)
        stats[3]+=1
assert stats[0]==1100 and stats[2]==150 and stats[3]>0
print("PASS graphs / explicit path orders / factor-free Pauli identities / biased bounds:",*stats)

A=rows(4,[(0,1),(1,2),(2,3)])
U=[1,2,4,8,15,15]
H=Counter(4-rank(random_diag(A,U,d)) for d in range(64))
assert H=={0:44,1:20}
print("PASS explicit rank-four exceptional row family")
