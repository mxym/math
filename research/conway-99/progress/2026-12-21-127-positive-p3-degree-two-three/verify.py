#!/usr/bin/env python3
"""Integer shadow of the n2=4 case for a true 127 with a positive P3."""
from collections import Counter
from itertools import combinations, permutations, product

L = range(5)
P = tuple(permutations(L))
L_PAIRS = tuple(combinations(L, 2))
# On five A zero seats, with one incidence edge per dark positive.
TRIANGLE_TAIL = (7, 9, 10, 20, 16)
SQUARE_LEAF = (7, 9, 18, 24, 4)
TRIANGLE_TWO_LEAVES = (7, 25, 10, 4, 16)
GROUP = (0,)*5+(1,)*5+(2,)*6

def bits(S):
    return sum(1 << i for i in S)

def relabelled(masks):
    return {tuple(sorted((bits(p[i] for i in L if m >> i & 1) for m in masks),
                         key=lambda m: (-m.bit_count(),m))) for p in P}

def B_masks(triples):
    lows = tuple(bits(S) for S in L_PAIRS)
    for doubles in combinations(lows, 4-2*triples):
        for tail in (map(bits,combinations(L,3)) if triples else (None,)):
            M = doubles if tail is None else (tail,)+doubles
            if any((a&b).bit_count()>1 for a,b in combinations(M,2)):
                continue
            deg = [sum(m>>i&1 for m in M) for i in L]
            if max(deg)>2:
                continue
            small = tuple(1<<i for i in L for _ in range(2-deg[i]))
            assert len(M)+len(small)==6
            yield M+small

def edge_assignments(M):
    d = [m.bit_count()-1 for m in M]
    Ap,Aq,B = [[i for i in range(16) if GROUP[i]==g and d[i]] for g in range(3)]
    shift = lambda i,j: (M[i]&M[j]).bit_count()
    cross = [(i,j) for i,j in product(Ap,Aq) if shift(i,j)<=1]
    own_B = [(h,k) for h,k in combinations(B,2) if shift(h,k)==0]
    for C in combinations(cross,4):
        residual = d.copy()
        for i,j in C:
            residual[i]-=1
            residual[j]-=1
        if min(residual)<0:
            continue
        assert sum(residual[i] for i in Ap)==sum(residual[j] for j in Aq)==1
        i = next(i for i in Ap if residual[i])
        j = next(j for j in Aq if residual[j])
        for h,k in own_B:
            remaining = residual.copy()
            remaining[h]-=1
            remaining[k]-=1
            assert min(remaining)>=0 and sum(remaining[x] for x in B)==2
            l,m = tuple(x for x in B for _ in range(remaining[x]))
            for a,b in {(l,m),(m,l)}:
                if shift(i,a)<=1 and shift(j,b)<=1:
                    yield C+((h,k),(i,a),(j,b))

def codegrees(M,E):
    N=[set() for _ in M]
    for i,j in E:
        N[i].add(j);N[j].add(i)
    for i,j in combinations(range(16),2):
        lower=(M[i]&M[j]).bit_count()+(GROUP[i]==GROUP[j])+len(N[i]&N[j])
        if lower>2-int(j in N[i]):
            return False
    for i in range(16):
        for l in L:
            lower=sum(M[j]>>l&1 for j in N[i])
            if lower>2-(M[i]>>l&1):
                return False
    return True

rows=Counter()
for name,A,triples in [
    ("triangle-tail",TRIANGLE_TAIL,1),
    ("square-leaf",SQUARE_LEAF,1),
    ("two-triangle-leaves",TRIANGLE_TWO_LEAVES,0),
]:
    for A2,B in product(relabelled(TRIANGLE_TWO_LEAVES),B_masks(triples)):
        M=A+A2+B
        if any(sum((m>>i&1)and(m>>j&1) for m in M)>2 for i,j in L_PAIRS):
            continue
        rows[name]+=1
        for E in edge_assignments(M):
            rows["edge-probes"]+=1
            if codegrees(M,E):
                rows["residual"]+=1

result=[rows[k] for k in ("triangle-tail","square-leaf","two-triangle-leaves","edge-probes","residual")]
print("three mask rows, edge probes, residual:", *result)
assert result == [280,275,177,1882,0]
