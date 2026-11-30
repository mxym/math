#!/usr/bin/env python3
"""Exact graph/support, residue-span and Gram fixtures, not an LWE instance."""
from collections import deque
from itertools import combinations, product
from math import gcd
from random import Random


def graph_ok(m, edges, live):
    neighbors = [set() for _ in range(m)]
    for i,j in edges:
        neighbors[i].add(j)
        neighbors[j].add(i)
    seen = {min(live)}
    pending = list(seen)
    while pending:
        i = pending.pop()
        for j in (neighbors[i] & live) - seen:
            seen.add(j)
            pending.append(j)
    return seen == live and all(neighbors[i] & live for i in set(range(m))-live)


def cols(m, edges, z):
    return [tuple(((-z[j] if k == i else z[i] if k == j else 0)) for k in range(m))
            for i,j in edges]


def field_rank(columns, p):
    piv = {}
    for v in columns:
        v = [a%p for a in v]
        for i in range(len(v)):
            a = v[i]
            if not a:
                continue
            if i not in piv:
                piv[i] = [c*pow(a,-1,p)%p for c in v]
                break
            v = [(c-a*d)%p for c,d in zip(v,piv[i])]
    return len(piv)


def exhaustive():
    seen=0
    for m in range(2,6):
        pairs=list(combinations(range(m),2))
        for mask in range(1<<len(pairs)):
            edges=[e for i,e in enumerate(pairs) if (mask>>i)&1]
            for sm in range(1,1<<m):
                live={i for i in range(m) if (sm>>i)&1}
                t=graph_ok(m,edges,live)
                for p in (2,3):
                    z=[(1+i%(p-1)) if i in live else 0 for i in range(m)]
                    assert (field_rank(cols(m,edges,z),p)==m-1)==t
                    seen+=1
    return seen


def tree_fixtures():
    count=0
    for m in range(3,8):
        best={}
        for seq in product(range(m),repeat=m-2):
            freq=tuple(seq.count(i) for i in range(m))
            support=frozenset(seq)
            d=1+max(freq)
            best[support]=min(best.get(support,m),d)
        for u in range(1,m+1):
            for S in combinations(range(m),u):
                S=set(S)
                d=min(d for P,d in best.items() if P<=S)
                assert d==1+(m-2+u-1)//u
                count+=1
    return count


def image(columns,q):
    m=len(columns[0])
    zero=(0,)*m
    todo=deque([zero]); found={zero}
    while todo:
        v=todo.popleft()
        for c in columns:
            w=tuple((x+y)%q for x,y in zip(v,c))
            if w not in found:
                found.add(w)
                todo.append(w)
    return found


def crt_fixtures():
    counts=[]
    # No entry unit for either row. First has one deleted vertex per
    # characteristic; second has nilpotents and disjoint visible pairs.
    for q,z,v,primes,k in ((30,(2,3,5),(2,-1,0),(2,3,5),1),
                           (12,(2,3,2,3),(-1,1,0,0),(2,3),2),
                           (35,(5,7,5,7),(3,-2,0,0),(5,7),2)):
        m=len(z)
        assert all(gcd(x,q)>1 for x in z) and sum(a*b for a,b in zip(z,v))%q==1
        ed=[(i,j) for i,j in combinations(range(m),2) if min(j-i,m-(j-i))<=k]
        W=cols(m,ed,z)
        assert all(sum(a*b for a,b in zip(z,c))==0 for c in W)
        for p in primes:
            assert field_rank(W,p)==m-1
            assert field_rank([v]+W,p)==m
        if q<=30:
            S=image([v]+W,q)
            assert len(S)==q**m
            S=image(W,q)
            assert len(S)==q**(m-1)
            assert all(sum(a*b for a,b in zip(z,s))%q==0 for s in S)
            counts.append((len(ed),len(S)))
    return counts


def gaussian_integer_gram():
    r=Random(245368)
    def mul(a,b):
        return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
    def conj(a):
        return (a[0],-a[1])
    def sq(a):
        return a[0]*a[0]+a[1]*a[1]
    count=0
    for _ in range(500):
        m=r.randrange(3,11)
        edges=[e for e in combinations(range(m),2) if r.randrange(3)==0]
        D=max(sum(i in e for e in edges) for i in range(m))
        z=[(r.randint(-4,4),r.randint(-4,4)) for i in range(m)]
        x=[(r.randint(-5,5),r.randint(-5,5)) for i in range(m)]
        per=sum(sq(tuple(u-v for u,v in zip(mul(conj(z[i]),x[j]),mul(conj(z[j]),x[i]))))
                for i,j in edges)
        assert per <= 2*D*max(map(sq,z))*sum(map(sq,x))
        count+=1
    return count


if __name__ == "__main__":
    print("PASS connected-domination vs rank cases:",exhaustive())
    print("PASS exact degree profiles:",tree_fixtures())
    print("PASS CRT and nilpotent fibers:",crt_fixtures())
    print("PASS Gaussian-integer quadratic forms:",gaussian_integer_gram())
