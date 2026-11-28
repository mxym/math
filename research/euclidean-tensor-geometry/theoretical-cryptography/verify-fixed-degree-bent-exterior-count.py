#!/usr/bin/env python3
"""Exact small exterior-form and Boolean fixtures for the fixed-degree note."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod
from random import Random


def qbin(n,k,q):
    if k<0 or k>n:
        return 0
    return prod(q**(n-i)-1 for i in range(k))//prod(q**(k-i)-1 for i in range(k))


def all_basis(n,w,q):
    for piv in combinations(range(n),w):
        free = [i for i in range(n) if i not in piv]
        table = [(a,b) for a,p in enumerate(piv) for b in free if b>p]
        for values in product(range(q),repeat=len(table)):
            B = [[int(i==p) for i in range(n)] for p in piv]
            for (a,b), v in zip(table,values):
                B[a][b] = v
            yield tuple(map(tuple,B))


def coeff(n,d):
    return list(combinations(range(n),d))


def exterior_fixture(n,d,q,exhaust=False):
    C = coeff(n,d)
    L = coeff(n,d-2)
    I = {u:i for i,u in enumerate(C)}
    # Direct coefficient of the double contraction indexed by (a,b,J).
    pairs_j = {}
    for J in L:
        pairs_j[J] = [(a,b,I[tuple(sorted((a,b)+J))],
                      (-1)**sum(k<a for k in J)*(-1)**sum(k<b for k in J))
                      for a in range(n) for b in range(a+1,n)
                      if a not in J and b not in J]
    @lru_cache(None)
    def pair_constraints(u,v):
        data = [[0]*len(C) for _ in L]
        for k,J in enumerate(L):
            for a,b,j,vsign in pairs_j[J]:
                data[k][j] = vsign*(u[a]*v[b]-u[b]*v[a]) % q
        if q==2:
            return tuple(sum(t<<j for j,t in enumerate(row)) for row in data)
        return tuple(tuple(row) for row in data)
    s = n-d
    U = {w:[tuple(pair_constraints(u,v) for u,v in combinations(B,2))
            for B in all_basis(n,w,q)] for w in range(2,s+2)}
    assert all(len(S)==qbin(n,w,q) for w,S in U.items())
    maxs = {w:qbin(s,w,q)+(q**n-q**s)*qbin(s,w-1,q)//(q**(w-1)*(q-1))
            for w in U}
    D = coeff(n,d-1)
    rand = Random(8220+n+d+q)
    samples = (list(product(range(q),repeat=len(C)))[1:] if exhaust else
               [tuple([1]+[0]*(len(C)-1))]+
                [tuple(rand.randrange(q) for _ in C) for _ in range(20)])
    stat = Counter()
    for c in samples:
        if not any(c):
            continue
        # Rank of the radical from contraction at every vector, checked by
        # a direct linear system (number of vectors) not Pluecker equations.
        rrows = []
        for J in D:
            rrows.append(tuple(((-1)**sum(k<a for k in J)
                                 *c[I[tuple(sorted((a,)+J))]]) % q
                                if a not in J else 0 for a in range(n)))
        rk = 0
        rrows = list(map(list,rrows))
        for a in range(n):
            k = next((k for k in range(rk,len(rrows)) if rrows[k][a]),None)
            if k is None:
                continue
            rrows[rk],rrows[k] = rrows[k],rrows[rk]
            v = rrows[rk][a]
            for k in range(rk+1,len(rrows)):
                u = rrows[k][a]
                rrows[k] = [(v*x-u*y)%q for x,y in zip(rrows[k],rrows[rk])]
            rk += 1
        cs = sum(x<<i for i,x in enumerate(c)) if q==2 else c
        @lru_cache(None)
        def valid(pair):
            if q==2:
                return all((row&cs).bit_count()%2==0 for row in pair)
            return all(sum(x*y for x,y in zip(row,cs))%q==0 for row in pair)
        assert rk==d or rk>=d+2
        for w,S in U.items():
            count = sum(all(valid(pair) for pair in B) for B in S)
            if rk==d:
                assert count==maxs[w], (n,d,q,cs,w,count)
            else:
                # Integer cross multiplication for the uniform gap bound.
                from fractions import Fraction
                delta = Fraction(1,4) if q==2 else 1-Fraction(2,q)
                gap = (delta*(1-Fraction(1,q**2))-Fraction(1,q**d)) * (
                     Fraction(q**n*qbin(s,w-1,q),q**(w-1)*(q-1)))
                assert maxs[w]-count>=gap, (n,d,q,cs,w,count,gap)
            stat[(rk,w)] += 1
    return n,d,q,dict(sorted(stat.items()))


def boolean_count(m,d,extra=(),slope=False):
    n,N = 2*m,1<<(2*m)
    assert all(a.bit_count()>=3 for a in extra)
    truth = []
    for a in range(N):
        x,y = a & ((1<<m)-1), a>>m
        target = y ^ ((1<<(m-1)) if slope and (y & 3)==3 else 0)
        truth.append(((x & target).bit_count()+((y&((1<<d)-1))==((1<<d)-1))
                    +sum((y & j)==j for j in extra))%2)
    FULL = (1<<N)-1
    masks = [(1<<i,FULL//((1<<(1<<i))+1)) for i in range(n)]
    val = sum(x<<i for i,x in enumerate(truth))
    def shift(f,a):
        while a:
            b = a & -a
            a ^= b
            d,M = masks[b.bit_length()-1]
            f = ((f&M)<<d)|((f>>d)&M)
        return f
    derivs = [shift(val,a)^val for a in range(N)]
    @lru_cache(None)
    def ok(a,b):
        return shift(derivs[a],b)==derivs[a]
    @lru_cache(None)
    def row(p,tail):
        q,out = tail,[]
        while True:
            out.append((1<<p)|q)
            if not q:
                return out
            q = (q-1)&tail
    total = 0
    for piv in combinations(range(n),m):
        free = (N-1)^sum(1<<a for a in piv)
        lines = [row(p,free & ~((1<<p)-1)) for p in piv]
        def go(A):
            if len(A)==m:
                return 1
            return sum(go(A+[b]) for b in lines[len(A)] if
                       all(ok(min(a,b),max(a,b)) for a in A))
        total += go([])
    return total


if __name__=="__main__":
    print("PASS exact exterior RREF fixtures:",[exterior_fixture(5,3,2,True),
           exterior_fixture(5,3,3),exterior_fixture(6,4,2)])
    counts = (boolean_count(4,3),boolean_count(5,4),
              boolean_count(5,4,(0b000111,)),boolean_count(5,4,(0b010011,)),
              boolean_count(5,4,slope=True))
    assert counts==(87,183,183,87,87)
    print("PASS complete truth-table M-space counts:",counts)
