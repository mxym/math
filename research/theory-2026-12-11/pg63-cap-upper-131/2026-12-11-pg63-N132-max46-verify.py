#!/usr/bin/env python3
from itertools import combinations_with_replacement
from math import comb as C
N=132
A=[
 (0,-1028123,0,0,222688,1759),
 (0,0,0,2318789,-92851,0),
 (0,0,-94,-140102,4907,0),
]
w={h:tuple(sum(A[k][j]*C(h-20,k) for k in range(3)) for j in range(6)) for h in range(20,47)}
V=[]
for hs in combinations_with_replacement(range(20,47),4):
 x,r=divmod(sum(hs)-N,3)
 if r or not 0<=x<=20 or any(not 0<=h-x<=45 for h in hs):continue
 s=0
 for i,h in enumerate(hs):
  m=N-h;t=[v-x for j,v in enumerate(hs) if i!=j]
  p=sum(C(b,2) for b in t);q=sum(C(b,3) for b in t)
  W=(364*x-121*h,364*C(x,2)-40*C(h,2),364*C(x,3)-13*C(h,3),364*p-121*C(m,2),364*q-40*C(m,3),364*x*p-40*h*C(m,2))
  s+=sum(a*b for a,b in zip(w[h],W))
 V.append((s,x,hs))
assert len(V)==4820 and min(V)==(71097283,17,(45,46,46,46)) and max(s for s,x,hs in V)==402017642970
print('Exact #090 N=132 max h<=46 flag separator:',len(V),min(V),max(s for s,x,hs in V))
