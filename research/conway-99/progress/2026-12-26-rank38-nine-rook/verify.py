#!/usr/bin/env python3
"""Exact complete catalogue of affine native 123 Gram matrices, of order 9 and real rank at most 5."""
from itertools import product, combinations, permutations
from collections import Counter
from functools import lru_cache
A=(-8,1,10)
def matrix(v): return tuple(map(tuple,v))
@lru_cache(maxsize=300000)
def det(B):
 if not B:return 1
 if len(B)==1:return B[0][0]
 return sum((-1)**j*b*det(tuple(r[:j]+r[j+1:] for r in B[1:])) for j,b in enumerate(B[0]) if b)
def adj(B):
 k=len(B)
 return matrix([[(-1)**(i+j)*det(tuple(row[:i]+row[i+1:] for row in B[:j]+B[j+1:])) for j in range(k)]for i in range(k)])
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def iso(m,h):
 cand=[[j for j in range(9) if sorted(m[i])==sorted(h[j])]for i in range(9)]
 def rec(img):
  if len(img)==9:return True
  i=len(img)
  return any(j not in img and all(m[i][x]==h[j][y] for x,y in enumerate(img)) and rec(img+(j,)) for j in cand[i])
 return rec(())
def pairgram(S,adjacent):
 return matrix([[28 if i==j else 10 if adjacent(x,y) else -8 for j,y in enumerate(S)]for i,x in enumerate(S)])
R=pairgram(list(product(range(3),repeat=2)),lambda x,y:x[0]==y[0] or x[1]==y[1])
J=pairgram(list(combinations(range(5),2))[1:],lambda x,y:bool(set(x)&set(y)))
def catalogue(k):
 E=list(combinations(range(k),2));perms=[tuple(E.index(tuple(sorted((g[i],g[j])))) for i,j in E) for g in permutations(range(k))]
 seen=set();freq=Counter();types=Counter();vec=list(product(A,repeat=k))
 for lab in product(A,repeat=len(E)):
  if lab in seen:continue
  seen.update(tuple(lab[i]for i in p)for p in perms)
  freq['orbits']+=1;bb=[[28 if i==j else 0 for j in range(k)]for i in range(k)]
  for (i,j),x in zip(E,lab):bb[i][j]=bb[j][i]=x
  B=matrix(bb)
  if any(det(tuple(row[:t]for row in B[:t]))<=0 for t in range(1,k+1)):continue
  freq['positive']+=1; d=det(B);ad=adj(B)
  assert all(dot(B[i],ad[j])==d*(i==j)for i in range(k)for j in range(k))
  X=[];XA=[]
  for x in vec:
   y=tuple(dot(row,x)for row in ad)
   if dot(x,y)==28*d:X.append(x);XA.append(y)
  CC=[[dot(y,x)for x in X]for y in XA]
  for c in combinations(range(len(X)),9-k):
   if any(CC[i][j] not in (d*A[0],d*A[1],d*A[2])for i,j in combinations(c,2)):continue
   m=matrix([B[i]+tuple(X[j][i]for j in c)for i in range(k)]+[X[i]+tuple(CC[i][j]//d for j in c)for i in c])
   qr,qj=iso(m,R),iso(m,J)
   assert qr+qj==1,(k,lab,c)
   types['rook' if qr else 'johnson']+=1
 print(k,dict(freq),dict(types))
 return types
if __name__=='__main__':
 found=[catalogue(k)for k in range(1,6)]
 assert all(not c for c in found[:4]) and set(found[4])=={'rook','johnson'}
 full=list(combinations(range(5),2))
 K=pairgram(full,lambda x,y:bool(set(x)&set(y)))
 for j in range(10):assert K[0][j]==K[full.index((0,2))][j]+K[full.index((1,3))][j]-K[full.index((2,3))][j]
 print('PASS: no rank 1..4; only 3x3 rook and J(5,2) minus a vertex at rank 5; missing Johnson site is an affine integral native 123.')