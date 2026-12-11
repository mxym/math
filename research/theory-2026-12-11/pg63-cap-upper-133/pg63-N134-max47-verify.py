#!/usr/bin/env python3
from itertools import combinations_with_replacement
from math import comb as C
N=134
A=[
 (0,0,0,-7004173734,109125852,-21784852),
 (0,0,74361455,1503599373,-42163851,4001257),
 (-757106076,0,-2955015,-91445098,1812930,0),
 (19462619,-551263,43019,1567275,24514,-7400),
]
w={h:tuple(sum(A[k][j]*C(h-22,k) for k in range(4)) for j in range(6)) for h in range(22,48)}
V=[]
for hs in combinations_with_replacement(range(22,48),4):
 x,r=divmod(sum(hs)-N,3)
 if r or not 0<=x<=20 or any(not 0<=h-x<=45 for h in hs):continue
 s=0
 for i,h in enumerate(hs):
  m=N-h;t=[v-x for j,v in enumerate(hs) if i!=j]
  p=sum(C(b,2) for b in t);q=sum(C(b,3) for b in t)
  W=(364*x-121*h,364*C(x,2)-40*C(h,2),364*C(x,3)-13*C(h,3),364*p-121*C(m,2),364*q-40*C(m,3),364*x*p-40*h*C(m,2))
  s+=sum(a*b for a,b in zip(w[h],W))
 V.append((s,x,hs))
assert len(V)==4841 and min(V)==(6238394768,2,(23,23,47,47)) and max(s for s,x,hs in V)==71664645261722
print('Exact #090 N=134 max h<=47 flag separator:',len(V),min(V),max(s for s,x,hs in V))
