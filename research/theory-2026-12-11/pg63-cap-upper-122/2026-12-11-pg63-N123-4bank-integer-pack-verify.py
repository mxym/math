#!/usr/bin/env python3
"""Exact integer fractional-matching witness verification; SciPy finds (but does not validate) witnesses."""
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


from itertools import permutations
import random
import sys
KIND=sys.argv[1]
assert KIND in ("Delta","Gamma")
X,A,_=model((0,0,0,0,0,1) if KIND=="Delta" else (0,0,0,1,1,1));IV={a:i for i,a in enumerate(V)}
maps=set()
for p in permutations(range(5)):
 def f(v):return tuple(v[j] for j in p)
 for s in product((1,2),repeat=5):
  q=lambda v:tuple(z*w%3 for z,w in zip(f(v),s))
  if {q(v) for v in A}!=set(A):continue
  if {norm(q(x)) for x in X}!=set(X):continue
  maps.add(tuple(IV[q(v)] for v in V))
print('affine linear maps',len(maps),flush=True)
W=set();orb=[]
for u,v in product(range(243),repeat=2):
 if (u,v) in W:continue
 O={(z[u],z[v]) for z in maps}
 assert (u,v) in O and not W&O
 W|=O;orb.append((u,v,len(O)))
assert len(W)==243**2 and len(orb)==(513 if KIND=='Delta' else 7839)
print('pair-shift orbits',len(orb),flush=True)
D=[{s:[] for s in product((1,2),repeat=2)} for _ in V]
for i,a in enumerate(A):
 for j,b in enumerate(A):
  for k,c in enumerate(A):
   for u,v in product((1,2),repeat=2):
    z=IV[add(add(a,b,u),c,v)]
    D[z][u,v].append((i,j,k))

from scipy.sparse import csc_matrix
from scipy.optimize import linprog
import numpy as np
if len(sys.argv)>2: lo,hi=map(int,sys.argv[2:])
else: lo,hi=0,len(orb)
assert 0<=lo<hi<=len(orb)
worst=49;total=0
for t,(i,j,w) in enumerate(orb):
 if not lo<=t<hi:continue
 u,v=V[i],V[j]
 y=IV[scale(2,add(u,v))];z=IV[add(v,u,-1)]
 for sg,tg in product((1,2),repeat=2):
  a=3-sg;b=3-tg
  R=[(bb,tuple(U)) for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])] for U in data]
  k=len(R);I=[36*b+r for bb,U in R for b,r in zip(bb,U)]
  P=csc_matrix((np.ones(3*k),(I,np.repeat(np.arange(k),3))),shape=(144,k))
  res=linprog(-np.ones(k),A_ub=P,b_ub=np.ones(144),method='highs')
  assert res.success
  a=np.maximum(0,np.floor(res.x*4095)).astype(int)
  cap=[0]*144
  for m,(bb,U) in zip(a,R):
   for b,r in zip(bb,U):cap[36*b+r]+=int(m)
  val=int(sum(a));worst=min(worst,val/4096)
  assert all(x<=4096 for x in cap)
  assert val>(44 if KIND=='Delta' else 41)*4096,(i,j,sg,tg,val,len(R))
  total+=1
 if t%100==99:print(KIND,'certified',t+1,total,worst,flush=True)
assert total==4*(hi-lo)
print('N123 exact four-bank lower bound',KIND,lo,hi,total,worst,flush=True)
