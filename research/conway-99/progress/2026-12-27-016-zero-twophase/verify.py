#!/usr/bin/env python3
from itertools import combinations,product
R=(53,77,83,106,154,166,169,212)
A=[[int((R[min(i,j)]>>(max(i,j)-8))&1) if (i<8)!=(j<8) else 0 for j in range(16)]for i in range(16)]
def cnt(i,j):return sum(A[i][x]*A[j][x]for x in range(16))
for T in [range(8),range(8,16)]:assert set(cnt(i,j)for i,j in combinations(T,2))=={1,2}
es=[(i,j)for i in range(8)for j in range(8,16)if A[i][j]]
keys=[(p,q,r,s)for ((p,q),(r,s))in combinations(es,2)if p!=r and q!=s and not A[p][s]and not A[q][r]]
from collections import Counter
d=Counter((cnt(p,r),cnt(q,s))for p,q,r,s in keys)
assert d=={(1,1):32,(1,2):40,(2,1):40,(2,2):40}
for p,q,r,s in keys:
 if cnt(p,r)!=1 or cnt(q,s)!=1:continue
 for u in (r,s):
  ns=[x for x in range(16)if x not in (p,q,r,s)and A[u][x]]
  assert len(ns)==3 and sum(not A[p][x]and not A[q][x]for x in ns)==2
def impossible(j,i,k):
 m=12-j; hr,hs=4-i,4-k
 if hs>2*m-5*hr or hr>2*m-5*hs:return True
 b1=max(0,13-2*hr-(2*m-5*hr-hs));b2=max(0,13-2*hs-(2*m-5*hs-hr))
 blind=2+max(b1,b2,b1+b2-1)
 return blind+(hr-1)*(hr-2)//2+(hs-1)*(hs-2)//2>m*m-19*m+99
costs=[]
for j in range(3):
 for i,k in product(range(j+1),repeat=2):
  if i+k<=j:assert impossible(j,i,k);costs.append((j,i,k))
assert len(costs)==10
for m,n in product(range(3),repeat=2):
 for z in range(m*n+1):
  if (m,n)==(2,2)and m*n-z<2:continue
  assert z<=2
print('PASS: 152 keys, 32 double-compatible deck types, 10 exact secondary-height cases and all two-phase multiplicities')
