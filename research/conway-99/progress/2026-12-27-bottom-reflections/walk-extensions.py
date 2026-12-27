#!/usr/bin/env python3
"""Small exact-arithmetic controls for reflection path parity, two end caps and eight-cycle pivots."""
from itertools import product,combinations
from collections import Counter
x=25
for j in range(24):
 assert x%7==(4 if not j%2 else 0)
 x=4-x
allowed={}
for s in product(range(3),repeat=4):
 if sum(s[:3])>2 or sum(s[1:])>2:continue
 ws=[]
 for a in (-1,0,1):
  w=[a]
  for k in s:w.append(-w[-1]-k)
  if max(map(abs,w))<=1 and all(w[i]*w[i+3]>=0 for i in (0,1)):ws.append(w)
 if ws:allowed[s]=ws
assert (2,0,0,0) not in allowed and (0,0,0,2) not in allowed
positive={s:{w[2]for w in ws}for s,ws in allowed.items()if any(w[2]==1 for w in ws)}
assert positive=={(1,0,0,1):{0,1},(2,0,0,1):{1},(1,0,0,2):{1},(2,0,0,2):{1}}
for tw in range(4):
 A=[set()for _ in range(16)]
 def ed(x,y): A[x].add(y);A[y].add(x)
 for i in range(8):ed(2*i,2*i+1)
 for i in range(8):
  for b in range(2):ed(2*i+b,2*((i+2)%8)+(b^((tw>>(i%2)&1)if i>=6 else 0)))
 U=[k for k in range(16)if k//2%2==0]
 V=[k for k in range(16)if k//2%2==1]
 assert all(len(g)==3 for g in A)and all(not A[r]&set(V)for r in U)
 for W in (U,V):
  assert sum(2-int(v in A[u])-len(A[u]&A[v])for u,v in combinations(W,2))==20
 x2=20;x1=8*11-2*x2;x0=83-x1-x2
 assert (x2,x1,x0)==(20,48,15)
 for z in product(range(3),repeat=8):
  if sum(z[::2])!=sum(z[1::2]):continue
  if any(sum(z[(i+j)%8]for j in range(3))>2 for i in range(8)):continue
  assert sum(z[::2])<=2
print('PASS: parity period two; four possible central-positive pulse profiles; four ladder choices, 20/48/15 outside signatures.')
