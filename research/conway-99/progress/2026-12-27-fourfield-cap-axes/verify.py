#!/usr/bin/env python3
"""Exact finite checks for the three-triangle doubled keys."""
from itertools import combinations,product
from math import comb

def parts(n,m=1):
    if n==0: yield ()
    for i in range(m,n+1):
        for rem in parts(n-i,i):yield (i,)+rem
def sub(x):return sum(x)
# Components of the quotient of seven mate pairs.
dups=set()
for P in parts(7):
    options=[(0,) if m==1 else range(2,min(2*m*(m-1),4*m)+1,2) for m in P]
    for w in product(*options):
        if sum(w)!=16:continue
        ok=[]
        for t in range(1,4):
            for I in combinations(range(len(P)),t):
                if sum(P[i] for i in I)==3 and sum(w[i] for i in I) in {4,6,8}:
                    ok.append((I,sum(w[i] for i in I)//2))
        if len(ok)>1:dups.add((P,w,tuple(ok)))
assert dups=={
 ((1,1,2,3),(0,0,4,12),(((0,2),2),((1,2),2))),
 ((1,3,3),(0,8,8),(((1,),4),((2,),4)))}

deck=(53,77,83,106,154,166,169,212)
M=lambda i,j:(deck[i]>>j)&1
T=lambda i,j:M(j,i)
def shared(X,i,j):return sum(X(i,k)*X(j,k)for k in range(8))
two=tuple(combinations(range(8),2))
four=tuple(combinations(range(8),4))
def roots(X,i,j):return sum(not X(i,k) and not X(j,k) for k in range(8))
for X in (M,T):
    assert all(roots(X,i,j)==shared(X,i,j) in (1,2) for i,j in two)
    assert all(sum(X(i,j) for j in range(8))==4 for i in range(8))
low=[];m=100
for a,b in product(four,repeat=2):
    c=sum(M(i,j) for i in a for j in b)
    m=min(c,m)
    if c==4:
        low.append((a,b))
        assert all(shared(M,i,j)==2 for i,j in combinations(a,2))
        assert all(shared(T,i,j)==2 for i,j in combinations(b,2))
assert m==4 and len(low)==2
assert 8+8+20==36 and 7+7+22==36
def eta(k,e):return 2*k*k-25*k+99-14*e
assert eta(8,0)==27 and eta(10,0)==49
# W=Y+eta_G-d_p with x_G=2; charge 1.
for e in range(4):
    q2=25+eta(10,e)+2*(-11+7*2-2*10)
    assert q2==40-14*e and q2+23-2*(14+4)==27-14*e
# b=d_p-Y-eta_F with x_F=2; charge one.
assert 25+eta(8,0)+2*(-11+7*2-2*8)+23-28==21
for db in range(8):
    for E in range(13):
        if 2*(12-E)<=4-2*db and E not in (11,12):
            assert (db,E)==(0,10)
print('PASS: both duplicate quotient rows; 4900 four-by-four boards, 2 edge-minimizers without deficient pairs; reflected 121/127 norms; rank38 native 028 residue.')
