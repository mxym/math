#!/usr/bin/env python3
"""The remaining low-rank presentations, restricted lift test and positive controls."""
from itertools import product,combinations
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json,sys
from collections import defaultdict
assert __debug__
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def scale(t,a):return tuple(t*x%3 for x in a)
def norm(a):return scale(next(x for x in a if x),a)
P=[p for p in product(range(3),repeat=6)if any(p)and p==norm(p)]
assert len(P)==364
T={'123','124','245','345','135','146','156','236','256','346'}
Hill=[p for p in P if ''.join(str(i+1)for i,x in enumerate(p)if x)in T or all(p)and p.count(1)%2==0]
def chart(n):
 j=n.index(1)
 strip=lambda x:x[:j]+x[j+1:]
 K=sorted(norm(strip(x))for x in Hill if not dot(x,n))
 A=sorted(strip(scale(dot(x,n),x))for x in Hill if dot(x,n))
 assert len(K)==20 and len(A)==36
 return K,A
def rank(rows):
 m=[list(u)for u in rows];i=0
 for j in range(len(m[0])):
  t=next((k for k in range(i,len(m))if m[k][j]),None)
  if t is None:continue
  m[i],m[t]=m[t],m[i]
  m[i]=scale(m[i][j],m[i])
  for k in range(i+1,len(m)):
   if m[k][j]:m[k]=[(a-m[k][j]*b)%3 for a,b in zip(m[k],m[i])]
  i+=1
 return i
def counts(x):return [x.count(i)for i in range(3)]

def transpose(m):return list(map(list,zip(*m)))
def sms(v):return ''.join(str(t)for t in v)
def matmul(m,v):return tuple(dot(r,v)for r in m)
def addr(x,y):return tuple((t+u)%3 for t,u in zip(x,y))
def physical(g,mask):
 K,A=chart([(0,0,0,0,0,1),(0,0,0,1,1,1)][g])
 J=[x+(0,)for x in K]+[x+(1,)for x in A]
 return {x for j,x in enumerate(J)if not (1|(mask<<20))>>j&1}

def geometry(g,m):
 H={norm(x)for x in physical(g,m)}
 assert len(H)==46
 assert not any(norm(tuple((v+t*w)%3 for v,w in zip(x,y)))in H for x,y in combinations(H,2)for t in (1,2))
 cuts=[sum(not dot(p,x)for x in H)for p in P]
 assert max(cuts)==19
 W=[i for i,k in enumerate(cuts)if k==19]
 V=[i for i,k in enumerate(cuts)if k==18]
 return H,W,V
