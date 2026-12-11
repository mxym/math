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


from itertools import permutations
import random
import sys
X,A,_=model((0,0,0,0,0,1));IV={a:i for i,a in enumerate(V)}

KIND="Gamma"
X,A,_=model((0,0,0,1,1,1))
A=set(A);X=set(X)
origin=min(A); A0={add(a,origin,-1) for a in A}
span=[(0,0,0,0,0)]
req=[]
while len(span)<243:
 b=max((x for x in A0 if x not in span),key=lambda z:sum(add(y,z,c) in A0 for y in span for c in (1,2)))
 u=[add(y,b) for y in span]; v=[add(y,b,2) for y in span]
 req.append(([y in A0 for y in u],[y in A0 for y in v]))
 span+=u+v
assert len(req)==5
vals=[[IV[add(x,y)] for y in V] for x in V]
N=[IV[scale(2,y)] for y in V]
isA=[x in A for x in V]
counts=[0]*6;maps=[]
def f(S,Y,k):
 counts[k]+=1
 if k==5:
  P=[0]*243
  for a,b in zip(span,S):P[IV[a]]=b
  if {norm(V[P[IV[x]]]) for x in X}==X:
   t=IV[add(dst,V[P[IV[origin]]],-1)]
   assert len(set(P))==243 and P[0]==0 and {V[vals[P[IV[x]]][t]] for x in A}==A
   maps.append((P,t))
  return
 D,E=req[k]
 for y in Y:
  P=vals[y]
  if any(t!=isA[P[x]] for x,t in zip(S,D)):continue
  Q=vals[N[y]]
  if any(t!=isA[Q[x]] for x,t in zip(S,E)):continue
  NS=S+[P[x] for x in S]+[Q[x] for x in S]
  f(NS,Y-set(NS),k+1)
for dst in sorted(A):
 newA={add(a,dst,-1) for a in A}
 isA=[x in newA for x in V]
 f([0],{IV[a] for a in newA}-{0},0)
print(KIND,'all affine preserving side & cut',len(maps),counts,flush=True)

assert len(maps)==720
A=sorted(A)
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
count=0;small=49
for sg,tg in product((1,2),repeat=2):
 W=set();M=[]
 for i,j in product(range(243),repeat=2):
  if (i,j) in W:continue
  O={(vals[P[i]][IV[scale(2-sg,V[t])]],vals[P[j]][IV[scale(-tg,V[t])]]) for P,t in maps}
  assert (i,j) in O and not W&O
  W|=O;M.append((i,j))
 assert len(W)==59049
 for i,j in M:
  a=3-sg;b=3-tg
  u,v=V[i],V[j]
  y=IV[scale(2,add(u,v))];z=IV[add(v,u,-1)]
  R=[(bb,tuple(U)) for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])] for U in data]
  K=len(R);I=[36*h+x for h0,U in R for h,x in zip(h0,U)]
  P=csc_matrix((np.ones(3*K),(I,np.repeat(np.arange(K),3))),shape=(144,K))
  lp=linprog(-np.ones(K),A_ub=P,b_ub=np.ones(144),method='highs')
  assert lp.success
  BANK=[A,A,[add(u,x,sg) for x in A],[add(v,x,tg) for x in A]]
  w=np.maximum(0,np.floor(lp.x*4095)).astype(int)
  d=[0]*144
  for f,(B,U) in zip(w,R):
   if not f: continue
   Z=[BANK[h][j] for h,j in zip(B,U)]
   x0,x1,x2=Z
   assert ((add(x0,x1)==x2) if B in ((0,1,2),(1,2,3)) else (add(x0,x1,-1)==x2) if B==(0,1,3) else add(add(x0,x1),x2)==(0,0,0,0,0))
   for h,x in zip(B,U):d[36*h+x]+=int(f)
  val=int(sum(w));assert max(d)<=4096 and val>44*4096,(i,j,sg,tg,val)
  small=min(small,val/4096);count+=1
 print('N123 Gamma certified affine orbit sign',sg,tg,'cumulative',count,'min',small,flush=True)
print("N123 Gamma full affine strict greater than 44 integer bound",count,small,flush=True)
