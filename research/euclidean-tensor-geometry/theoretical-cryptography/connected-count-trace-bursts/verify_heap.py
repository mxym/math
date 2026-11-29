#!/usr/bin/env python3
"""Exact finite checks of count cuts by adjacent-swap orbits, no theorem used."""
from collections import defaultdict, deque
from itertools import combinations, product

A=range(4)
PAIRS=list(combinations(A,2))
WORDS=[w for n in range(5) for w in product(A,repeat=n)]

def counts(w):
    return tuple(w.count(a) for a in A)

def brute_orbit(w,I):
    out={w}; todo=deque([w])
    while todo:
        v=todo.popleft()
        for i in range(len(v)-1):
            if tuple(sorted(v[i:i+2])) in I:
                t=v[:i]+v[i:i+2][::-1]+v[i+2:]
                if t not in out:
                    out.add(t); todo.append(t)
    return out

def pair_key(w,I):
    return (counts(w),tuple(tuple(c for c in w if c in e) for e in PAIRS if e not in I))

def heap_cut(w,I,c):
    remaining=list(c); take=set()
    for i,a in enumerate(w):
        if remaining[a]:
            remaining[a]-=1; take.add(i)
    if any(remaining) or any(i not in take and j in take and
                             tuple(sorted((w[i],w[j]))) not in I
                             for j in range(len(w)) for i in range(j)):
        return None
    return (pair_key(tuple(a for i,a in enumerate(w) if i in take),I),
            pair_key(tuple(a for i,a in enumerate(w) if i not in take),I))

orbit_n=cut_n=injection_n=nested_n=ratio_n=0
for bits in range(1<<len(PAIRS)):
    I={e for j,e in enumerate(PAIRS) if (bits>>j)&1}
    unseen=set(WORDS); distinct_keys=set()
    while unseen:
        w=min(unseen)
        orbit=brute_orbit(w,I); unseen-=orbit
        assert len({pair_key(v,I) for v in orbit})==1
        assert pair_key(w,I) not in distinct_keys
        distinct_keys.add(pair_key(w,I)); orbit_n+=1
        direct=defaultdict(set)
        for v in orbit:
            for j in range(len(v)+1):
                direct[counts(v[:j])].add((pair_key(v[:j],I),pair_key(v[j:],I)))
        for c in product(*(range(n+1) for n in counts(w))):
            dec=heap_cut(w,I,c)
            assert direct[c]==(set() if dec is None else {dec})
            cut_n+=1
            if dec is not None:
                assert dec[0][0]==c
                injection_n+=1
        for c,d in product(list(direct),repeat=2):
            if direct[c] and direct[d] and all(x<=y for x,y in zip(c,d)):
                v=next(v for v in orbit if counts(v[:sum(d)])==d)
                assert heap_cut(v[:sum(d)],I,c) is not None
                nested_n+=1
    # Projective edge constraints for count vectors with small coordinates.
    coords=[c for c in product(range(3),repeat=4) if any(c)]
    def connected(S):
        reach={min(S)}
        for _ in S:
            reach|={u for u in S if any(v!=u and tuple(sorted((u,v))) not in I for v in reach)}
        return reach==S
    masks={c:{i for i,t in enumerate(c) if t} for c in coords}
    legal=[c for c in coords if connected(masks[c])]
    for a,b in product(legal,repeat=2):
        if not all(a[i]*b[j]==a[j]*b[i] for i,j in PAIRS if (i,j) not in I):
            continue
        if connected(masks[a]|masks[b]):
            assert masks[a]==masks[b]
            assert all(a[i]*b[j]==a[j]*b[i] for i,j in PAIRS)
        else:
            assert not masks[a]&masks[b]
            assert all(tuple(sorted((x,y))) in I for x in masks[a] for y in masks[b])
        ratio_n+=1
print("heap orbits / cuts / valid splits / nested cuts:",orbit_n,cut_n,injection_n,nested_n)
print("connected-mask projective-ratio cases:",ratio_n)
