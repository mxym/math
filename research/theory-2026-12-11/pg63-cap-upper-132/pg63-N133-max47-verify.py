#!/usr/bin/env python3
from itertools import combinations_with_replacement
from math import comb as C
N=133
A=[
 (0,0,0,-19751860127764,528548227193,1751086398),
 (0,0,-4274895692,533864271257,-7272663736,150918924),
 (690221419982,0,-1440452371,-17677907639,256842472,-436143469),
 (-9147316406,0,98833173,2035154440,-25833409,1681272),
 (-1907301219,127796637,-7233104,-57734031,-92180,514046),
]
w={h:tuple(sum(A[k][j]*C(h-21,k) for k in range(5)) for j in range(6)) for h in range(21,48)}
V=[]
for hs in combinations_with_replacement(range(21,48),4):
 x,r=divmod(sum(hs)-N,3)
 if r or not 0<=x<=20 or any(not 0<=h-x<=45 for h in hs):continue
 s=0
 for i,h in enumerate(hs):
  m=N-h;t=[v-x for j,v in enumerate(hs) if i!=j]
  p=sum(C(b,2) for b in t);q=sum(C(b,3) for b in t)
  W=(364*x-121*h,364*C(x,2)-40*C(h,2),364*C(x,3)-13*C(h,3),364*p-121*C(m,2),364*q-40*C(m,3),364*x*p-40*h*C(m,2))
  s+=sum(a*b for a,b in zip(w[h],W))
 V.append((s,x,hs))
assert len(V)==5334 and min(V)==(82304077475,18,(46,47,47,47)) and max(s for s,x,hs in V)==2741537586889631
print('Exact #090 N=133 max h<=47 flag separator:',len(V),min(V),max(s for s,x,hs in V))
