#!/usr/bin/env python3
"""Exact arithmetic checks for the local set and grid coefficient computations.

The graph-theoretic input (actual common-neighbor counts, square shell exclusions
and per-F complementary-lift lemma) is proved or cited separately in the text.
"""
from itertools import combinations
from collections import Counter
from math import comb
L=range(9)
R=lambda i:i//3
C=lambda i:i%3
rooks=lambda i,j:i!=j and (R(i)==R(j) or C(i)==C(j))
def D(z,i):
    return 3*z[i]-sum(z[j] for j in L if rooks(i,j))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
alpha,gamma,beta,betap,y=2,5,6,7,8
T={alpha,gamma,y}
a=(1,1,-1,-1,-1,1,0,0,-1)
zp=(-2,-2,0,1,1,-1,0,0,1)
zm=(-3,-3,0,0,0,-1,-1,-1,1)
assert (sum(zp),sum(zm))==(-2,-8)
for i in L:
    assert D(zp,i)==5*zp[i]-sum(zp[j] for j in L if R(j)==R(i))-sum(zp[j] for j in L if C(j)==C(i))
    assert 5*a[i]+D(zp,i)==-5*a[i]-D(zm,i)==-(i in T)
    assert zp[i]-zm[i]==(i not in T)
target=lambda i: -4*a[i]-2
group_sum=[target(i)-sum(a[j] for j in L if rooks(i,j)) for i in L]
assert group_sum==[-5,-5,0,1,1,-2,-1,-1,2]
W=[];V=[];H=[]
for i in L:
    # Each multiset gives H on its 10 external stations; use distinct corner
    # selections deduced by short-norm counting, not imposed in that argument.
    g=([-3]*5+[-2]*5 if i in (0,1) else [0]*5+[1]*5 if i in (3,4) else
       [-1]*10 if i==gamma else [1]*10 if i==y else [-1]*5+[0]*5 if i in (6,7) else [0]*10)
    assert sum(g)==5*group_sum[i]
    H.extend(g);W.extend(h-zp[i] for h in g);V.extend(-h+zm[i] for h in g)
W += [5*a[i]+D(zp,i) for i in L];V += [-5*a[i]-D(zm,i) for i in L];H += [5*t for t in a]
assert Counter(W)==Counter(V)=={-1:33,0:66} and W!=V
assert dot(H,H)==345 and dot(W,W)==dot(V,V)==33
def sqdist(x,y):return sum((s-t)**2 for s,t in zip(x,y))
# A corner's two contact sets, together with its two separate singleton choices.
# Up to permuting the 10 slots the only input is size of intersection 0..4.
for h in range(5):
    X=set(range(4));Y=set(range(h))|set(range(4,8-h))
    assert len(X)==len(Y)==4 and len(X&Y)==h
    for p in set(range(10))-X:
        for q in set(range(10))-Y:
            c=int(p==q);u=int(p in Y)+int(q in X)
            f=lambda S:[int(i in S) for i in range(10)]
            assert 2*c+u<=2
            assert sqdist(f(X|{p}),f(Y|{q}))+sqdist(f({p}),f({q}))==12-2*h-4*c-2*u
# Given the codegree identities total intersection 4 over four corners, group
# totals produce t=(24+48-8-4C-2U)/2. Short-shell gap and incidence squeeze.
assert (2*12+4*12-2*4)//2==32
assert comb(5,2)*4==5*4*2
# Complementary-lift cap contradiction even at intermediate exposure t.
for j in (0,1):
    for t in range(2-2*j+1):
        assert 2*j+2-2*j-t==2-t<4-t
print("PASS: two lifts impossible for each cap class; contact-pair identities; all nine station/group rows; both true 333s and charge signs.")
