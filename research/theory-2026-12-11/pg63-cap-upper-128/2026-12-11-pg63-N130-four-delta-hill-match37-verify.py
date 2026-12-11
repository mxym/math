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
X,A,_=model((0,0,0,0,0,1));IV={a:i for i,a in enumerate(V)}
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
assert len(W)==243**2
print('pair-shift orbits',len(orb),flush=True)
D=[{s:[] for s in product((1,2),repeat=2)} for _ in V]
for i,a in enumerate(A):
 for j,b in enumerate(A):
  for k,c in enumerate(A):
   for u,v in product((1,2),repeat=2):
    z=IV[add(add(a,b,u),c,v)]
    D[z][u,v].append((i,j,k))
r=random.Random(20261211)
g=37
M=Counter();bad=[];worst=40
for t,(i,j,w) in enumerate(orb):
 u,v=V[i],V[j]
 y=IV[scale(2,add(u,v))];z=IV[add(v,u,-1)]
 for sg,tg in product((1,2),repeat=2):
  a=3-sg;b=3-tg
  E=[]
  for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])]:
   for U in data:
    E.append((sum(1<<(36*k+l) for k,l in zip(bb,U)),bb,U))
  best=[];n=0
  for q in range(300):
   r.shuffle(E);s=0;L=[]
   for e,bb,U in E:
    if s&e:continue
    s|=e;L.append((bb,U))
   if len(L)>len(best):best=L
   if len(best)>=g:break
  n=len(best);M[n]+=1;worst=min(worst,n)
  if n<g:bad.append((u,v,sg,tg,n));print('failed',len(bad),t,bad[-1],flush=True)
  marks=set()
  B=[A,A,[add(u,x,sg) for x in A],[add(v,x,tg) for x in A]]
  for bb,U in best:
   H=list(zip(bb,U));assert len(H)==3 and not (set(H)&marks);marks.update(H)
   a0,a1,a2=[B[k][l] for k,l in H]
   assert ({(0,1,2):lambda:add(a0,a1)==a2,(0,1,3):lambda:add(a0,a1,-1)==a2,
             (0,2,3):lambda:add(add(a0,a1),a2)==(0,0,0,0,0),
             (1,2,3):lambda:add(a0,a1)==a2}[bb])()
 if t%100==99:print('4H progress',t+1,'worst',worst,'bad',len(bad),flush=True)
assert len(orb)==513 and sum(w for _,_,w in orb)==59049 and sum(M.values())==2052 and not bad
assert M=={39:598,38:490,40:446,37:271,41:193,42:47,43:6,44:1}
print('4H final',len(orb),M,worst,len(bad),bad[:100],flush=True)
