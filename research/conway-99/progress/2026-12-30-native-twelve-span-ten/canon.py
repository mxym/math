from itertools import combinations
from functools import lru_cache
from collections import Counter
from pathlib import Path
from sys import argv
def row(L):
 g,*K=map(int,L.split());adj=[0]*12
 def put(i,j,e):
  if e:adj[i]|=1<<j;adj[j]|=1<<i
 for j in range(9):
  for i in range(j):put(i,j,g>>(j*(j-1)//2+i)&1)
 for j,t in enumerate(K[:3],9):
  for i in range(9):put(i,j,t>>i&1)
 for (j,i),t in zip([(10,9),(11,9),(11,10)],K[3:]):put(i,j,t)
 return adj
def canon(A):
 def rec(P):
  while True:
   Q=[]
   for cell in P:
    m={}
    for i in range(len(A)):
     if cell>>i&1:m.setdefault(tuple((A[i]&b).bit_count() for b in P),0);m[tuple((A[i]&b).bit_count() for b in P)]|=1<<i
    Q.extend(m[x]for x in sorted(m))
   if len(Q)==len(P):break
   P=Q
  if len(P)==len(A):
   V=[b.bit_length()-1 for b in P];return sum((A[i]>>j&1)<<k for k,(i,j)in enumerate(combinations(V,2)))
  r=min((k for k,z in enumerate(P)if z.bit_count()>1),key=lambda k:P[k].bit_count());cs=P[r];a=[]
  while cs:
   b=cs&-cs;cs-=b
   if any(A[b.bit_length()-1]^A[j] in(0,b|1<<j)for j in a):continue
   a.append(b.bit_length()-1)
  return min(rec(P[:r]+[1<<i,P[r]^(1<<i)]+P[r+1:])for i in a)
 return rec([(1<<len(A))-1])
