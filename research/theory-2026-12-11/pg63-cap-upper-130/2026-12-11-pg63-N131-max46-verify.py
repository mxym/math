#!/usr/bin/env python3
from itertools import combinations_with_replacement
from math import comb as C
N=131
A=[
 (0,0,0,31708315,-667400,20243),
 (0,-2133726,415739,1157021,-59243,-503),
 (0,156517,-32387,-95603,2950,0),
]
w={h:tuple(sum(A[k][j]*C(h-19,k) for k in range(3)) for j in range(6)) for h in range(19,47)}
V=[]
for hs in combinations_with_replacement(range(19,47),4):
 x,r=divmod(sum(hs)-N,3)
 if r or not 0<=x<=20 or any(not 0<=h-x<=45 for h in hs):continue
 s=0
 for i,h in enumerate(hs):
  m=N-h;t=[v-x for j,v in enumerate(hs) if i!=j]
  p=sum(C(b,2) for b in t);q=sum(C(b,3) for b in t)
  W=(364*x-121*h,364*C(x,2)-40*C(h,2),364*C(x,3)-13*C(h,3),364*p-121*C(m,2),364*q-40*C(m,3),364*x*p-40*h*C(m,2))
  s+=sum(a*b for a,b in zip(w[h],W))
 V.append((s,x,hs))
assert len(V)==5281 and min(V)==(540138152,3,(24,24,46,46)) and max(s for s,x,hs in V)==215663656180
print('Exact #090 N=131 max h<=46 flag separator:',len(V),min(V),max(s for s,x,hs in V))
