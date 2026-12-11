#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)


# Normalize a quadric with the literal q restriction; V coordinates omit p's first nonzero index.
def model(p):
 j=next(i for i,a in enumerate(p) if a)
 strip=lambda a:a[:j]+a[j+1:]
 ins=lambda y,t:y[:j]+((t-dot(p[:j]+p[j+1:],y))%3,)+y[j:]
 X=sorted({norm(strip(a)) for a in Hill if not dot(p,a)})
 A=sorted({strip(scale(dot(p,a),a)) for a in Hill if dot(p,a)})
 U=sorted(u for u in V if not dot(ins(u,1),ins(u,1)))
 assert len(X)==20 and len(A)==36 and set(A)<=set(U)
 return X,A,U
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1

for p in ((0,0,0,0,0,1),(0,0,0,1,1,1)):
 X,A,U=model(p); I={a:i for i,a in enumerate(A)}
 hist=Counter();least=36;argc=[]
 for j,u in enumerate(V):
  for sg in (1,2):
   E0=[]
   for a,x in enumerate(A):
    for b,y in enumerate(A):
     if (z:=scale(sg,add(add(x,y),u,-1))) in I:
      E0.append((1<<a,1<<b,1<<I[z],a,b,I[z]))
   st=j*2+sg; best=[];E=E0[:]
   if p==(0,0,0,0,0,1) and j==103 and sg==2:best=[(0,31,34),(1,1,12),(3,27,24),(4,18,4),(7,8,14),(8,30,25),(9,24,30),(11,19,1),(13,21,29),(14,4,11),(16,7,7),(17,20,26),(19,10,3),(20,26,17),(21,29,13),(22,23,32),(23,32,22),(24,17,21),(25,28,10),(27,9,31),(28,15,20),(30,25,8),(31,34,0),(32,22,23),(34,3,28)]
   for t in range(5000 if not best else 0):
    for k in range(len(E)-1,0,-1):
     st=(1664525*st+1013904223)&0xffffffff
     l=st%(k+1);E[k],E[l]=E[l],E[k]
    x=y=z=0;M=[]
    for a,b,c,*q in E:
     if (x&a or y&b or z&c):continue
     M.append(q);x|=a;y|=b;z|=c
    if len(M)>len(best):best=M
    if len(M)>=25:
     assert all(len({q[k] for q in M})==len(M) for k in range(3))
     assert all(add(A[a],A[b])==add(u,A[c],sg) for a,b,c in M)
     break
   assert len(best)>=25 and all(len({q[k] for q in best})==len(best) for k in range(3))
   assert all(add(A[a],A[b])==add(u,A[c],sg) for a,b,c in best)
   hist[len(best)]+=1
   if len(best)<least:least=len(best);argc=[(j,sg)]
   elif len(best)==least:argc.append((j,sg))
 assert sum(hist.values())==486
 print("MATCH25",p,dict(hist),"least",least,flush=True)
