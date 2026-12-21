#!/usr/bin/env python3
"""Integer-only checks for the tiny incidence and accounting steps."""
from itertools import combinations, product
rows=[{(i+j)%7 for j in (0,1,3)} for i in range(7)]
assert {len(rows[i]&rows[j]) for i,j in combinations(range(7),2)}=={1}
decks=[sum(j in rows[i] for i in A for j in B)
       for A in combinations(range(7),3) for B in combinations(range(7),3)]
assert len(decks)==1225 and max(decks)==6
assert {x for x in product((1,8),repeat=3) if sum(x)==24}=={(8,8,8)}
assert all(1+a+b!=24 for a,b in product((1,8),repeat=2))
assert 3*22-99==-33 and 39-3==36
assert 4*22-99==-11 and 23-6==17 and 22+23-2*(22-4)==9
assert (6*4)//3==8
for M in (18,25):
    lists=[x for x in product((1,8),repeat=3) if 1+sum(x)==M]
    assert lists and all(x.count(1)==(M==18) for x in lists)
print('PASS 1225 Fano incidence windows, maximum six labels; eight-preimage and spread arithmetic')

from fractions import Fraction as Q
from math import ceil
for m, e_expected, r_expected in [(48,73,42),(49,79,46)]:
    e_floor=min(e for e in range(m*(m-1)//2+1)
        if (2*m*(m-1)+2*e)**2 <=
        28*(4*(m-1)*m*m+8*e*m+2*e*m*m-4*e*e))
    assert e_floor==e_expected
    def F(s):
        if s<=4:
            return 36*s
        if s<=8:
            return 144+(m-24)*(s-4)
        return Q((m+12)*s,2)
    R=[]
    for t in range(2*m//3+1):
        most=max(F(s)+F(t-s) for s in range(t+1))
        R.append(max(e_floor-3*t,ceil(Q(m*t-most,4))))
    assert min(R)==r_expected and R.index(r_expected)==11
    assert r_expected+m=={48:90,49:95}[m]
    print('PASS m',m,'A1 edges >=',e_floor,'R edges >=',min(R))
assert 340==2*(2**2+4)+32*3**2+9*2**2
assert 6*21+30*7==336<340
assert 23 not in [a+b for a,b in product((1,8),repeat=2)]
assert (22-(22+1+1),22-(15+1+1))==(-2,5)
