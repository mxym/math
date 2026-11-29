"""Exact finite checks for period classes and Perron-mode normalization."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

def law(P, mu, n):
    d = len(P)
    cells = defaultdict(Q)
    for i, w in enumerate(mu):
        if w:
            cells[(tuple(int(j==i) for j in range(d)), i)] += w
    for _ in range(n-1):
        nxt = defaultdict(Q)
        for (v,i), w in cells.items():
            for j,p in enumerate(P[i]):
                if p:
                    q = list(v); q[j] += 1
                    nxt[(tuple(q),j)] += w*p
        cells = nxt
    out = defaultdict(Q)
    for (v,_),p in cells.items():
        out[v] += p
    assert sum(out.values()) == 1
    return dict(out)

def chain_cycle(q):
    return [[Q(j == (i+1)%q) for j in range(q)] for i in range(q)]

def mixed_periodic(q, width):
    # Complete consecutive blocks; each source has a distinct law on
    # its next class. Values are rational; no state can hold.
    d = q*width
    P = []
    for i in range(d):
        row = [0]*d
        w = [1+(i+2*j+1)%5 for j in range(width)]
        for j,v in enumerate(w):
            row[((i//width+1)%q)*width+j] = Q(v,sum(w))
        P.append(row)
    return P

def degree_projection(v,q,w):
    return tuple(sum(v[w*i:w*(i+1)]) for i in range(q))

endpoints = agreeing = differing = 0
for q in range(2,9):
    P = chain_cycle(q)
    start = [[Q(i==j) for i in range(q)] for j in range(q)]
    for n in range(1,4*q+2):
        tables = [law(P, mu, n) for mu in start]
        if n%q==0:
            assert all(u==tables[0] for u in tables)
            agreeing += q
        else:
            assert len({tuple(u) for u in tables}) == q
            differing += q
        endpoints += sum(map(len,tables))

compositions=0
for q,w in product((2,3,4),(2,3)):
    P = mixed_periodic(q,w)
    d = len(P)
    starts = [[Q(1,d)]*d,[Q(i==d-1) for i in range(d)]]
    for n in range(1,9):
        k,r=divmod(n,q)
        expected={tuple(k+int(((j-i)%q)<r) for j in range(q)) for i in range(q)}
        for mu in starts:
            for v in law(P,mu,n):
                assert degree_projection(v,q,w) in expected
                compositions += 1
print("Periodic exact count endpoints / agreeing / separated start-horizons:", endpoints, agreeing, differing)
print("Weighted periodic count-support compositions:", compositions)
