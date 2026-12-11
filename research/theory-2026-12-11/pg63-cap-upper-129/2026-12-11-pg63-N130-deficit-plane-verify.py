#!/usr/bin/env python3
"""Exact optional replacement for the prime-field Ward step in the h46 argument."""
from itertools import product, combinations_with_replacement
from math import comb
P=tuple(v for v in product(range(3),repeat=3) if any(v) and next(x for x in v if x)==1)
L=tuple(tuple(int(sum(x*y for x,y in zip(u,v))%3==0) for v in P) for u in P)
assert len(P)==len(L)==13
assert len(set(L))==13 and all(sum(l)==4 for l in L)
assert all(sum(x*y for x,y in zip(a,b))==1 for i,a in enumerate(L) for b in L[:i])
M={tuple(x+y for x,y in zip(a,b)) for a,b in combinations_with_replacement(L,2)}
assert len(M)==91
D=set();count=0
I=tuple(tuple(i for i,x in enumerate(l) if x) for l in L)
for S in combinations_with_replacement(range(13),8):
 count+=1
 d=[0]*13
 for i in S:d[i]+=1
 if all(sum(d[i] for i in q)>=2 for q in I):D.add(tuple(d))
assert count==comb(20,8)==125970
assert D==M and len(D)==91
print('h46 SEPARATE elementary projection certificate: all 125970 deficits; exactly 91 two-line sums')
