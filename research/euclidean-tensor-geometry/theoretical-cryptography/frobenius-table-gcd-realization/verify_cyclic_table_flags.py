#!/usr/bin/env python3
"""Finite abstract Frobenius-table and scale-obstruction checks."""
from itertools import permutations, product
from random import Random

def mul(a,b):
    return tuple(a[i] for i in b)
def cycletype(g):
    seen=set()
    typ=[]
    for x in range(len(g)):
        if x in seen:
            continue
        z=0
        while x not in seen:
            seen.add(x)
            z+=1
            x=g[x]
        typ.append(z)
    return tuple(sorted(typ))
def powers(g):
    H={g}
    h=mul(g,g)
    while h not in H:
        H.add(h)
        h=mul(g,h)
    return H
def cosets(G, H):
    return {frozenset(mul(g,h) for h in H) for g in G}
def truncated_monoid(vs, R):
    zero=(0,)*len(vs[0])
    stack=[zero]
    seen={zero}
    while stack:
        e=stack.pop()
        for v in vs:
            z=tuple(a+b for a,b in zip(e,v))
            if z not in seen and max(z)<=R:
                seen.add(z)
                stack.append(z)
    return seen

G=list(permutations(range(4)))
types={cycletype(g):g for g in G}
rng=Random(173)
trials=26
count=0
for t in range(trials):
    prescribed={typ:[] for typ in types}
    for j in range(6):
        g=rng.choice(G)
        fs=tuple({z for z in (tuple(rng.randrange(4) for _ in range(3))
                              for i in range(3)) if any(z)})
        if not fs:
            fs=((1,0,0),)
        for typ in {cycletype(h) for h in powers(g)}:
            prescribed[typ].append(fs)
    panels={typ:cosets(G,powers(g)) for typ,g in types.items()}
    for h in G:
        wanted={(0,0,0)}
        actual={(0,0,0)}
        for vs in prescribed[cycletype(h)]:
            wanted |= truncated_monoid(vs,7)
        for typ, Cs in panels.items():
            if any(frozenset(mul(h,c) for c in C)==C for C in Cs):
                for vs in prescribed[typ]:
                    actual |= truncated_monoid(vs,7)
        assert wanted==actual
        count+=1
print(f"S4 table trials={trials}; coset-fixed-point support comparisons={count}")

# Independently exercise the finite latest-index bound with actual sums.
checked=0
for k in range(1,7):
    for trial in range(100):
        vs=[tuple(rng.randrange(7) for j in range(k)) for _ in range(7)]
        last=lambda v:max((i for i,z in enumerate(v) if z),default=-1)
        C0=max(max(v) for v in vs)+1
        a=[rng.randrange(12) for v in vs]
        e=tuple(sum(t*v[i] for t,v in zip(a,vs)) for i in range(k))
        for i in range(k):
            late=sum(t*v[i] for t,v in zip(a,vs) if last(v)>i)
            assert late <= C0*sum(e[i+1:])
            if e[i]>C0*sum(e[i+1:]):
                assert any(t and last(v)==i for t,v in zip(a,vs))
        checked+=1
for k in range(1,7):
    vs=[tuple(int(j==i) for j in range(k)) for i in range(k)]
    e=tuple(21**(k-i) for i in range(k))
    assert all(e[i]>19*sum(e[i+1:]) for i in range(k))
    if k<=3:
        assert truncated_monoid(vs,5)==set(product(range(6),repeat=k))
print(f"latest-index additive checks={checked}; full orthant scale examples=6")
