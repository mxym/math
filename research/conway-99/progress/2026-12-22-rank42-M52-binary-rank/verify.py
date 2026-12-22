#!/usr/bin/env python3
"""Replay the 24 axial-to-diagonal pairings, using exact arithmetic."""
from collections import Counter
from itertools import permutations
A = ((1,0),(6,0),(0,1),(0,6))
B = ((2,2),(2,5),(5,2),(5,5))
forbidden = {14,16,18,20,24}
def dot(v,w):
    return sum(a*b for a,b in zip(v,w))
def norm(v):
    return dot(v,v)%7
def min_half(q):
    return next(t for t in range(14,100,2) if t not in forbidden and (9*t-6*q)%7==0)
def max_diff(v,w):
    # Charge-four lower bound on the sum gives squared difference <=84.
    r=norm(tuple(a-b for a,b in zip(v,w)))
    return max(t for t in range(2,85,2) if (9*t-6*r)%7==0)
out=Counter()
for p in permutations(B):
    d = tuple(tuple(a-b for a,b in zip(u,v)) for u,v in zip(A,p))
    r = sorted(norm(tuple(4*(u+v) for u,v in zip(d[0],di))) for di in d[1:])
    maxima = sorted(max_diff(u,v) for u,v in zip(A,p))
    lo, hi = sum(map(min_half,r)), sum(maxima)
    assert 4*lo > hi
    out[tuple(r),tuple(maxima),lo,hi//4]+=1
assert out=={
    ((4,4,6),(74,78,78,78),84,77):8,
    ((3,4,4),(74,74,74,78),82,75):8,
    ((0,3,6),(74,74,78,78),90,76):4,
    ((0,6,6),(78,78,78,78),92,78):2,
    ((0,3,3),(74,74,74,74),88,74):2,
}
for row,n in sorted(out.items()):
    print(n,*row)
print("PASS: all 24 possible pairings")

# Orthogonal signed transform after the four identical pair sums.
from itertools import product
A0=((1,0),(0,1),(2,2),(2,5))
H=((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1))
from collections import Counter
dist=Counter()
for eps in product((-1,1),repeat=4):
    w=[tuple(4*sum(e*s*v[k] for e,s,v in zip(eps,row,A0))%7
             for k in range(2)) for row in H]
    dist[tuple(sorted(3*norm(v)%7 for v in w))]+=1
assert dist=={(2,2,4,4):16}
assert sum(next(t for t in range(14,100,2) if t%7==r and t not in forbidden)
           for r in (2,2,4,4))==124
print("PASS: all 16 Hadamard sign choices, total norm >=124")
