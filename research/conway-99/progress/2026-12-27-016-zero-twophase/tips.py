#!/usr/bin/env python3
"""Zhang, Yongxian: exhaustive finite ordinary-core cycle and tip checks."""
from itertools import combinations
from collections import Counter
R=(53,77,83,106,154,166,169,212)
def E(x,y):
    return int((x<8)!=(y<8) and R[min(x,y)]>>(max(x,y)-8)&1)
I=range(16)
def cn(x,y):
    return sum(E(x,i)*E(y,i) for i in I)
P=[a for a in combinations(range(8),2) if cn(*a)==1]
N=[a for a in combinations(range(8,16),2) if cn(*a)==1]
assert len(P)==len(N)==8
A={}
def sq(p,w):
    return sum(E(p,b)*E(w,a)*E(a,b) for a in range(8) for b in range(8,16) if a!=p and b!=w)
for p in P:
    for n in N:
        L=[(x,y) for x in p for y in n if E(x,y)]
        if len(L)==1:A[p,n]=L[0]
assert len(A)==len(set(A.values()))==16
G={u:[y if x==u else x for x,y in A if u in (x,y)] for u in P+N}
assert set(map(len,G.values()))=={2}
cy=[P[0],G[P[0]][0]]
while True:
    u=next(w for w in G[cy[-1]] if w!=cy[-2])
    if u==cy[0]:break
    assert u not in cy
    cy.append(u)
assert len(cy)==16
colors=[sq(*A[(x,y) if x in P else (y,x)]) for x,y in zip(cy,cy[1:]+cy[:1])]
assert set(colors)=={2,3} and all(colors[i]!=colors[(i+1)%16] for i in range(16))
for p,n in A:
    sites=p+n
    marks=[(x,y,z) for x in p for y in n if not E(x,y) for z in sites if z not in (x,y) and E(x,z)+E(y,z)==1]
    assert len(marks)==2
for edges in range(4):
    adj=lambda x,y: (0 if x==y or max(x,y)!=2 else edges>>min(x,y)&1)
    marks=[(x,2,1-x) for x in (0,1) if not adj(x,2) and adj(1-x,2)]
    assert len(marks)<=1
print('PASS: 8+8 single-cap diagonals, one 16-cycle, sixteen distinct edges alternating 2/3; 2 one-edge and at most 1 K2 tip marks.')
