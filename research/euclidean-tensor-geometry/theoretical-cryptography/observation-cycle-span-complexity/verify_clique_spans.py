#!/usr/bin/env python3
"""Compare span-enumeration on actual pair gadgets with direct clique search."""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache


def reduce(rows,d):
    a=[list(map(F,row)) for row in rows]
    k=0
    for j in range(d):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[i],a[k]=a[k],a[i]
        b=a[k][j]
        a[k]=[x/b for x in a[k]]
        for i,v in enumerate(a):
            if i!=k and v[j]:
                a[i]=[u-v[j]*w for u,w in zip(v,a[k])]
        k+=1
    return tuple(map(tuple,a[:k]))


def clique_graph(n,E,k):
    def p(i,v):
        return tuple(-v if j==0 else int(j==i) for j in range(k+1))
    L=[[[p(i,v),p(i,v)] for v in range(1,n+1)] for i in range(1,k+1)]
    for i,j in combinations(range(1,k+1),2):
        L.append([[p(i,a),p(j,b)] for x,y in E for a,b in ((x,y),(y,x))])
    nodes=len(L)
    G=[]
    for i,T in enumerate(L):
        for a,b in T:
            G += [(i,nodes,a),(nodes,(i+1)%len(L),b)]
            nodes+=1
    return nodes,G


def has_cycle(n,E):
    A=[[] for j in range(n)]
    for s,t in E:
        A[s].append(t)
    state=[0]*n
    def walk(s):
        if state[s]:
            return state[s]==1
        state[s]=1
        if any(walk(t) for t in A[s]):
            return True
        state[s]=2
        return False
    return any(walk(i) for i in range(n))


@lru_cache(None)
def masks(types,d):
    H=reduce(types,d)
    assert len(H)==d
    seen=set()
    keepers=[]
    for k in range(d):
        for S in combinations(types,k):
            F0=reduce(S,d)
            if F0 in seen:
                continue
            seen.add(F0)
            keep={p for p in types if len(reduce(F0+(p,),d))==len(F0)}
            keepers.append(keep)
    return keepers


def bad(n,G,d):
    types=tuple(sorted({p for s,t,p in G}))
    keepers=masks(types,d)
    yes=any(has_cycle(n,[(s,t) for s,t,p in G if p in keep]) for keep in keepers)
    return yes,len(keepers)


def main():
    checked=r=0
    n=4
    U=list(combinations(range(1,n+1),2))
    configs=[]
    for mask in range(1,2**len(U)):
        E=[e for i,e in enumerate(U) if mask>>i&1]
        for k in (2,3):
            configs.append((E,k))
    configs += [(U,4),(U[:-1],4),([(1,2),(2,3),(3,4),(1,4)],4)]
    for E,k in configs:
        m,G=clique_graph(n,E,k)
        b,t=bad(m,G,k+1)
        brute=any(set(combinations(C,2))<=set(E) for C in combinations(range(1,n+1),k))
        assert b==brute
        checked+=1
        r+=t
    print('{} loopless clique inputs; {} exact candidate spans PASS'.format(checked,r))


if __name__=='__main__':
    main()
