#!/usr/bin/env python3
"""Exact local spectral and signed-column checks. Python standard library."""
from itertools import product, combinations_with_replacement
from collections import Counter
from functools import reduce

P=((9,-9,-6,6),(-6,-6,9,9),(6,-9,6,9),(-9,6,9,6))
cols=[tuple((c*s)%7 for c in a) for a in zip(*P) for s in (-1,1)]
def is_zero(u):return all(sum(x)%7==0 for x in zip(*u))
def opp(a,b):return all((v+w)%7==0 for v,w in zip(a,b))
assert not any(is_zero(u) for u in combinations_with_replacement(cols,3))
for u in combinations_with_replacement(cols,4):
    if is_zero(u):
        assert any(opp(u[0],u[i]) and opp(*[u[j] for j in range(1,4) if j!=i]) for i in range(1,4))
def dot(x,y):return 3*sum(v*w for v,w in zip(x,y))%7
def mul(k,x):return tuple(k*v%7 for v in x)
V=[x for x in product(range(7),repeat=5) if any(x) and dot(x,x)==0]
assert len(V)==2400
def relations(x):
    proportional={mul(c,x):6+c for c in range(1,7)}
    return [proportional.get(y,dot(x,y)) for y in V]
I=relations(V[0]); D=[I.count(i) for i in range(13)]
assert D==[336]+[343]*6+[1]*6
w=[0,2,-2,0,0,0,0,0,21,0,21,0,0]
M=[]
for i in range(13):
    j=I.index(i); r=relations(V[j]);row=[0]*13
    for cell,edge in zip(I,r):row[cell]+=w[edge]
    M.append(row)
assert all(D[i]*M[i][j]==D[j]*M[j][i] for i,j in product(range(13),repeat=2))
def shift(A,c):
    return [[v+(c if i==j else 0) for j,v in enumerate(s)] for i,s in enumerate(A)]
def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
A=mm(M,shift(M,42))
Z=mm(shift(M,-42),shift(A,-3675))
assert all(v==0 for row in Z for v in row)
assert 44**2+42*44-3675>0
print("PASS: 2400 sites, 13 orbit sizes",D,"and (M-42I)(M^2+42M-3675I)=0; eigenvalues <44")
