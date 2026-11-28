#!/usr/bin/env python3
"""Exact PSD square and dyadic-oracle checks, independent of fibre enumeration."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random

def add(*matrices):
    return [[sum(vs) for vs in zip(*rs)] for rs in zip(*matrices)]
def inner(a,b):
    return sum(x*y for x,y in zip(a,b))
def mul(a,b):
    return [[inner(r,c) for c in zip(*b)] for r in a]
def zero(d):
    return [[F(0)]*d for _ in range(d)]
def outer(v,c=1):
    return [[c*x*y for y in v] for x in v]
def eye(d):
    return [[F(i==j) for j in range(d)] for i in range(d)]
def det_inverse(a):
    d = len(a)
    a = [list(map(F,r))+e for r,e in zip(a,eye(d))]
    det = F(1)
    for i in range(d):
        p = next(j for j in range(i,d) if a[j][i])
        if p != i:
            a[i],a[p] = a[p],a[i]
            det = -det
        v = a[i][i]
        det *= v
        a[i] = [x/v for x in a[i]]
        for j in range(d):
            if j!=i and a[j][i]:
                w = a[j][i]
                a[j] = [x-w*y for x,y in zip(a[j],a[i])]
    return det, [r[d:] for r in a]

rng = Random(3719160)
tests = equal = cross = modular = 0
for panel in range(22):
    d=3+panel%3
    P=frozenset(range(d))
    subsets=[frozenset(i for i in P if m>>i&1) for m in range(1<<d)]
    low=[set() for _ in P]
    for j in P:
        for i in range(j):
            if rng.randrange(3)==0:
                low[j].update(low[i]|{i})
    ideals=[I for I in subsets if all(low[i]<=I for i in I)]
    B=[[F(1+i,2) if i==j else F(0) for j in P] for i in P]
    items={}
    for I in ideals:
        K=P-I
        if not K:
            continue
        v=[rng.randrange(-2,3) if all(i in low[j] for j in K) else 0 for i in P]
        if any(v) and panel%5!=0:
            items[K]=outer(v,F(rng.randrange(1,5),7))
    hit={I:frozenset(k for k in items if k&I) for I in ideals}
    def atoms(j):
        return add(zero(d),*(items[k] for k in j))
    decomps={}
    for I in ideals:
        X=add(B,atoms(hit[I]))
        decomps[I]=det_inverse(X)[0]
    is_modular = True
    for I,J in product(ideals,repeat=2):
        X = add(B,atoms(hit[I&J]))
        C = atoms((hit[I]&hit[J])-hit[I&J])
        A,E = atoms(hit[I]-hit[J]),atoms(hit[J]-hit[I])
        N=add(X,C)
        det_n,inv_n=det_inverse(N)
        joined = decomps[I|J]
        met = decomps[I&J]
        obj = decomps[I]*decomps[J]/(joined*met)
        assert obj>=1
        if C!=zero(d):
            assert obj>=det_n/met>1
            cross += 1
        assert (obj==1)==(C==zero(d) and mul(mul(A,inv_n),E)==zero(d))
        is_modular &= obj==1
        equal += (obj==1)
        tests += 1
    endpoint = all(
        decomps[frozenset(low[i])|{i}]*decomps[P-U]
        == decomps[(P-U)|{i}]*decomps[frozenset(low[i])]
        for i in P for U in [frozenset(j for j in P if j==i or i in low[j])])
    assert endpoint == is_modular
    modular += is_modular
# Whitened orthogonality can be different from Euclidean orthogonality.
N=[[F(2),F(1)],[F(1),F(2)]]
A,B=outer([1,0]),outer([1,2])
assert mul(A,B)!=zero(2)
assert mul(mul(A,det_inverse(N)[1]),B)==zero(2)
assert det_inverse(add(N,A))[0]*det_inverse(add(N,B))[0] == (
    det_inverse(N)[0]*det_inverse(add(N,A,B))[0])

B1=outer([1,1])
assert mul(mul(A,det_inverse(N)[1]),B1)!=zero(2)
assert det_inverse(add(N,A))[0]*det_inverse(add(N,B1))[0] > (
    det_inverse(N)[0]*det_inverse(add(N,A,B1))[0])

def series(x,t):
    z=(x-1)/(x+1)
    k=z
    s=F(0)
    for i in range(t):
        s += k/F(2*i+1)
        k *= z*z
    return 2*s
eps=F(1,1<<75)
@lru_cache(None)
def round_log(x):
    y=x
    s=0
    while y<1:
        y*=2
        s-=1
    while y>2:
        y/=2
        s+=1
    t=54
    assert F(abs(s)+1,3**(2*t))<eps/4
    # The tail bound (abs(s)+1)*3**(-2*t) is strict from the rational series.
    approx=(series(y,t)+s*series(F(2),t))/2
    return round(approx/(eps/4))*(eps/4)

rounded=0
P=frozenset(range(3))
ss=[frozenset(i for i in P if m>>i&1) for m in range(1<<3)]
for q in ([F(1,2),F(5,4),F(6,5)],[F(1),F(1),F(1)],[F(8,7),F(1,3),F(2,5)]):
    r={I:F(1+sum((j+1) for j in I)) for I in ss}
    for I in ss:
        for j in I:
            r[I]*=q[j]
    d={I:round_log(r[I])-eps*len(I)**2 for I in ss}
    for I,J in product(ss,repeat=2):
        assert d[I]+d[J]>=d[I|J]+d[I&J]
        assert r[I]>=r[J] or d[I]<d[J]
        rounded+=1
print("square panels / equalities / shared atoms / modular laws / rounded comparisons:",
      tests,equal,cross,modular,rounded)
print("independent interaction fixtures:",2)
