#!/usr/bin/env python3
"""Independent threshold-rank optimum, leaves, subdivision and integer covers."""
from itertools import combinations, product
from random import Random


def rank(n,edges):
    blocks=[{i} for i in range(n)]
    for u,v in edges:
        X=next(C for C in blocks if u in C)
        Y=next(C for C in blocks if v in C)
        if X is not Y:
            X.update(Y)
            blocks.remove(Y)
    return n-len(blocks)


def contact_at(n,E,m,L,a):
    W=sum(rank(n,[(u,v) for u,v in E if a[u]+a[v]<=L-j])
          for j in range(1,L+1))
    return m*sum(a)+(m-1)*W


def contact(n,E,m,L):
    return min(contact_at(n,E,m,L,a) for a in product(range(L+1),repeat=n))


def cover(n,E,L):
    return min(sum(a) for a in product(range(L+1),repeat=n)
               if all(a[u]+a[v]>=L for u,v in E))


def crown(n,E):
    return 2*n,tuple(E)+tuple((i,n+i) for i in range(n))


def subdiv(n,E):
    extra=[]
    for e,(i,j) in enumerate(E):
        u=n+2*e;v=u+1
        extra.extend(((i,u),(u,v),(v,j)))
    return n+2*len(E),tuple(extra)


def covers_by_masks(n,E):
    return min(mask.bit_count() for mask in range(1<<n)
               if all(mask>>u&1 or mask>>v&1 for u,v in E))


full=small=steps=0
for n in range(1,5):
    allE=tuple(combinations(range(n),2))
    for mask in range(1<<len(allE)):
        E=tuple(e for i,e in enumerate(allE) if mask>>i&1)
        g,F=crown(n,E)
        tau=cover(n,E,1)
        twice=cover(n,E,2)
        for L in range(1,8):
            value=(L//2)*twice+(L%2)*tau
            assert cover(n,E,L)==value
            for m in (2,3,4):
                # Fix the leaves to zero, but compare with every core valuation.
                got=min(contact_at(g,F,m,L,a+(0,)*n) for a in product(range(L+1),repeat=n))
                assert got==(m-1)*L*n+value
                small+=1
                if n<=3 and L<=3:
                    assert contact(g,F,m,L)==got
                    full+=1
        # Exercise the elementary descent by a literal choice of maximum incident level.
        rng=Random(n*101+mask+4221)
        for _ in range(8):
            L=7
            a=[rng.randrange(L+1) for i in range(n)]
            for v in range(n):
                if not any(v in e and a[e[0]]+a[e[1]]<L for e in E):
                    continue
                pre=contact_at(g,F,3,L,tuple(a)+(0,)*n)
                a[v]+=1
                assert contact_at(g,F,3,L,tuple(a)+(0,)*n) < pre
                steps+=1

subchecks=0
for n in range(1,5):
    allE=tuple(combinations(range(n),2))
    for mask in range(1<<len(allE)):
        E=tuple(e for i,e in enumerate(allE) if mask>>i&1)
        L,F=subdiv(n,E)
        assert covers_by_masks(L,F)==covers_by_masks(n,E)+len(E)
        assert sum((u,v) in F or (v,u) in F for u,v in combinations(range(L),2))==len(F)
        adj=[{(v if i==u else u) for u,v in F if i in (u,v)} for i in range(L)]
        assert all(not adj[u]&adj[v] for u,v in F)
        subchecks+=1

E=tuple(combinations(range(4),2))
assert cover(4,E,1)==3 and cover(4,E,2)==4
print("leaf reductions:",full,"full valuation panels;",small,"all core valuation panels;",
      steps,"strict descents;",subchecks,"3-edge substitutions")
print("integral slope, odd gap: K4 source, gap 1")
