#!/usr/bin/env python3
"""Exact local h46 check for the standalone local h46 structural theorem, N129 continuation. Python 3.10+ and GNU C++17.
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
V4=list(product(range(3),repeat=4));N=81;P=projective(V4);IO={x:i for i,x in enumerate(V4)}
ADD=[[IO[add(a,b)] for b in V4] for a in V4];NEG=[IO[scale(2,a)] for a in V4]
THIRD=[[1<<NEG[ADD[i][j]] for j in range(N)] for i in range(N)]
FULL=(1<<N)-1
J0=[(0,1,4,8,13,17,23,25),(0,1,4,8,13,17,23,27),(0,1,4,8,13,17,24,28)]
V5=list(product(range(3),repeat=5));P5=projective(V5)
def find(hole,K,n):
 H=tuple(sorted(hole));L={w:i for i,w in enumerate(H)}
 adj=[sum(1<<j for j,y in enumerate(H) if i!=j and norm(add(x,y,-1)) not in K) for i,x in enumerate(H)]
 th=[[1<<L[z] if (z:=scale(2,add(x,y))) in L else 0 for y in H] for x in H]
 def color(P):
  out=[];k=0
  while P:
   U=P;k+=1
   while U:
    b=U&-U;i=b.bit_length()-1;P^=b;U&=~(b|adj[i]);out.append((i,k))
  return out
 def v(P,S,n):
  if not n:return True
  if P.bit_count()<n:return False
  for i,c in reversed(color(P)):
   if c<n:return False
   P^=1<<i
   U=P&adj[i]
   for j in S:U&=~th[i][j]
   if v(U,S+[i],n-1):return True
  return False
 return v((1<<len(H))-1,[],n)


allK=[]
for Jidx in J0:
 J={P[i] for i in Jidx}
 Jsort=sorted(J);E=[sum(1<<j for j,y in enumerate(V4) if i!=j and norm(add(x,y,-1)) not in J) for i,x in enumerate(V4)]
 # Polar masks for actual 19-point obstruction from a nine-solid anywhere in K18.
 cut=[]
 for u in projective(V4):
  H=[0,0,0];cap0=8-sum(dot(u,x)==0 for x in J)
  for i,v in enumerate(V4):H[dot(u,v)]|=1<<i
  cut.extend((x,cap0) for x in H)
 cut.sort(key=lambda p:p[1])
 def color(P0):
  ns=[];cs=[];k=0
  while P0:
   k+=1;W=P0
   while W:
    b=W&-W;i=b.bit_length()-1;P0^=b;W&=~(b|E[i]);ns.append(i);cs.append(k)
  return ns,cs
 def go(P0,k,L,W):
  if not k:
   if all((b&W).bit_count()<=q for b,q in cut):A.add(can(L))
   return
  if P0.bit_count()<k:return
  ns,cs=color(P0)
  for i,c in zip(reversed(ns),reversed(cs)):
   if c<k:return
   P0^=1<<i;bad=0
   for j in L:bad|=THIRD[i][j]
   go(P0&E[i]&~bad,k-1,L+[i],W|(1<<i))
 def can(A):return min(tuple(sorted(ADD[NEG[i]][j] for j in A)) for i in A)
 A=set();go(E[0],9,[0],1)
 M=set()
 for cols in permutations(Jsort,4):
  if rank3(list(cols))<4:continue
  for s in product((1,2),repeat=4):
   Q=[scale(c,x) for c,x in zip(s,cols)]
   f=lambda v:tuple(sum(x*y[j] for x,y in zip(v,Q))%3 for j in range(4))
   if {norm(f(a)) for a in J}==J:M.add(tuple(IO[f(v)] for v in V4))
 left=set(A);orbs=[]
 while left:
  B=min(left);Orb={can(tuple(g[i] for i in B)) for g in M}
  assert B in Orb and Orb<=left
  left-=Orb;orbs.append((B,len(Orb)))
 print('J8 K18',Jidx,len(A),len(M),len(orbs),Counter(w for B,w in orbs),flush=True)
 for A0,m in orbs:
  allK.append(tuple(sorted({norm(x+(0,)) for x in J}|{norm(V4[i]+(1,)) for i in A0})))
assert len(allK)==68
def combine(V,L):
 return tuple(sum(v[i]*c for v,c in zip(V,L))%3 for i in range(5))
REPS=[1,2,6,8,11,14,19]
MAPS=[
(3,2,((1, 2, 2, 2, 1), (1, 2, 1, 0, 1), (1, 1, 2, 0, 1), (0, 2, 2, 0, 1), (2, 0, 0, 1, 2))),
(4,1,((0, 0, 0, 0, 1), (1, 2, 1, 0, 1), (1, 1, 2, 0, 1), (0, 1, 1, 1, 0), (0, 1, 1, 0, 2))),
(5,2,((1, 0, 2, 1, 2), (1, 1, 1, 0, 0), (1, 0, 0, 2, 1), (0, 1, 0, 1, 1), (2, 1, 2, 0, 2))),
(7,6,((2, 2, 1, 1, 1), (0, 0, 0, 2, 0), (2, 0, 0, 0, 0), (1, 1, 0, 1, 0), (0, 0, 1, 0, 0))),
(9,8,((0, 0, 0, 0, 1), (0, 0, 2, 0, 0), (0, 2, 0, 0, 0), (0, 1, 1, 1, 0), (1, 0, 0, 0, 0))),
(10,2,((0, 2, 0, 2, 2), (1, 0, 1, 1, 0), (2, 1, 2, 1, 1), (2, 0, 1, 2, 1), (0, 1, 1, 0, 2))),
(12,6,((0, 0, 0, 0, 1), (0, 2, 0, 0, 0), (0, 0, 2, 0, 0), (0, 1, 1, 1, 0), (1, 0, 0, 0, 0))),
(13,11,((2, 1, 0, 2, 1), (0, 0, 2, 2, 2), (2, 2, 1, 1, 1), (1, 1, 0, 1, 0), (0, 1, 0, 1, 1))),
(15,14,((0, 0, 1, 0, 0), (0, 1, 1, 1, 0), (0, 2, 0, 1, 2), (1, 1, 2, 2, 1), (0, 0, 0, 0, 1))),
(16,14,((2, 2, 1, 1, 2), (0, 0, 0, 2, 0), (1, 0, 2, 0, 1), (2, 0, 2, 2, 0), (2, 0, 0, 0, 0))),
(17,14,((2, 0, 2, 2, 0), (2, 2, 0, 2, 0), (1, 2, 0, 2, 2), (0, 1, 0, 2, 1), (0, 0, 0, 2, 0))),
(18,14,((2, 2, 2, 0, 0), (0, 0, 1, 1, 1), (1, 0, 2, 1, 2), (2, 0, 0, 0, 0), (2, 0, 2, 2, 0))),
(20,1,((0, 0, 1, 1, 1), (2, 0, 1, 2, 1), (0, 0, 2, 0, 0), (0, 1, 0, 0, 0), (1, 0, 1, 1, 0))),
(21,8,((2, 1, 1, 1, 2), (0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (0, 2, 2, 2, 0), (1, 1, 2, 2, 2))),
(22,2,((2, 0, 0, 1, 2), (0, 1, 1, 1, 0), (1, 0, 0, 0, 0), (0, 0, 0, 2, 0), (2, 0, 1, 2, 1))),
(23,6,((0, 1, 1, 1, 0), (1, 1, 1, 0, 0), (1, 1, 2, 2, 2), (1, 1, 0, 1, 0), (0, 0, 2, 0, 0))),
(24,1,((0, 1, 0, 1, 1), (0, 0, 1, 1, 1), (2, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, 0, 2))),
(25,11,((0, 1, 0, 1, 1), (0, 0, 1, 1, 1), (2, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, 0, 2))),
(26,11,((1, 1, 1, 0, 0), (0, 0, 0, 0, 2), (0, 0, 0, 1, 0), (2, 0, 0, 0, 0), (0, 0, 1, 1, 1))),
(27,1,((0, 0, 0, 2, 0), (0, 0, 0, 0, 2), (2, 1, 1, 1, 2), (0, 2, 2, 0, 1), (1, 2, 0, 1, 2))),
(28,6,((0, 2, 2, 0, 1), (0, 0, 0, 2, 0), (1, 1, 0, 1, 0), (2, 2, 1, 1, 1), (2, 0, 0, 0, 0))),
(29,2,((0, 1, 0, 0, 0), (2, 1, 2, 0, 2), (2, 0, 0, 1, 2), (2, 2, 2, 0, 0), (2, 2, 1, 0, 2))),
(30,6,((0, 0, 1, 1, 1), (1, 0, 2, 1, 2), (0, 2, 2, 2, 0), (0, 0, 0, 0, 2), (0, 1, 0, 1, 1))),
(31,1,((1, 1, 1, 0, 0), (0, 0, 0, 0, 1), (0, 0, 2, 0, 0), (0, 2, 0, 0, 0), (0, 1, 1, 1, 0))),
(32,2,((2, 2, 2, 0, 0), (0, 0, 0, 0, 2), (0, 0, 1, 0, 0), (0, 1, 0, 0, 0), (0, 2, 2, 2, 0))),
(33,2,((0, 2, 2, 2, 0), (2, 0, 0, 1, 2), (2, 2, 1, 0, 2), (2, 1, 2, 0, 2), (2, 2, 2, 0, 0))),
(34,8,((1, 0, 1, 1, 0), (2, 2, 0, 2, 0), (0, 2, 0, 2, 2), (2, 0, 1, 2, 1), (1, 1, 2, 2, 2))),
(35,11,((2, 1, 0, 2, 1), (1, 0, 2, 1, 2), (2, 2, 1, 1, 1), (1, 1, 0, 1, 0), (0, 1, 0, 1, 1))),
(36,1,((1, 2, 1, 0, 1), (0, 2, 0, 0, 0), (0, 1, 1, 1, 0), (0, 0, 0, 0, 1), (0, 0, 2, 0, 0))),
(37,6,((0, 0, 2, 0, 0), (1, 1, 1, 0, 0), (1, 1, 2, 2, 2), (1, 1, 0, 1, 0), (0, 1, 1, 1, 0))),
(38,2,((2, 0, 1, 2, 1), (0, 1, 1, 1, 0), (1, 0, 0, 0, 0), (0, 0, 0, 2, 0), (2, 0, 0, 1, 2))),
(39,8,((1, 1, 2, 2, 2), (0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (0, 2, 2, 2, 0), (2, 1, 1, 1, 2))),
(40,1,((1, 0, 1, 1, 0), (0, 2, 0, 2, 2), (1, 2, 1, 0, 1), (2, 2, 1, 0, 2), (1, 2, 0, 1, 2))),
(41,8,((0, 0, 0, 0, 2), (0, 1, 0, 1, 1), (2, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 1, 1, 1))),
(42,1,((0, 0, 0, 0, 2), (0, 1, 0, 1, 1), (2, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 1, 1, 1))),
(43,8,((1, 1, 2, 2, 2), (2, 1, 1, 1, 2), (0, 0, 0, 0, 1), (0, 2, 2, 2, 0), (0, 0, 0, 1, 0))),
(44,11,((0, 0, 0, 0, 2), (0, 1, 0, 1, 1), (2, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 1, 1, 1))),
(45,8,((0, 0, 1, 1, 1), (1, 0, 0, 2, 1), (0, 2, 2, 0, 1), (2, 1, 1, 1, 2), (0, 2, 2, 2, 0))),
(46,2,((2, 0, 1, 2, 1), (2, 0, 0, 1, 2), (1, 0, 0, 0, 0), (0, 0, 0, 2, 0), (0, 1, 1, 1, 0))),
(47,6,((0, 0, 2, 0, 0), (0, 1, 1, 1, 0), (1, 1, 2, 2, 2), (1, 1, 0, 1, 0), (1, 1, 1, 0, 0))),
(48,6,((0, 0, 0, 0, 2), (2, 1, 2, 0, 2), (2, 1, 2, 1, 1), (2, 0, 2, 2, 0), (0, 0, 1, 0, 0))),
(49,1,((0, 1, 0, 0, 0), (0, 2, 2, 0, 1), (2, 0, 1, 2, 1), (0, 1, 0, 1, 1), (0, 0, 0, 1, 0))),
(50,6,((0, 1, 0, 1, 1), (1, 2, 1, 2, 2), (0, 0, 1, 0, 0), (0, 2, 0, 0, 0), (1, 1, 0, 1, 0))),
(51,6,((1, 0, 0, 2, 1), (0, 0, 2, 0, 0), (1, 2, 1, 2, 2), (1, 0, 1, 1, 0), (2, 2, 0, 2, 0))),
(52,2,((2, 0, 1, 2, 1), (0, 0, 0, 0, 1), (1, 2, 2, 2, 1), (0, 1, 1, 0, 2), (0, 0, 0, 1, 0))),
(53,2,((1, 0, 0, 2, 1), (1, 2, 2, 2, 1), (2, 0, 2, 2, 0), (0, 0, 2, 2, 2), (0, 1, 1, 0, 2))),
(54,2,((1, 0, 0, 2, 1), (2, 1, 2, 1, 1), (0, 1, 1, 0, 2), (2, 1, 2, 0, 2), (2, 1, 1, 1, 2))),
(55,6,((2, 0, 2, 2, 0), (0, 0, 2, 0, 0), (0, 0, 0, 0, 2), (0, 0, 1, 1, 1), (0, 2, 2, 2, 0))),
(56,2,((2, 2, 0, 2, 0), (1, 1, 1, 0, 0), (2, 1, 2, 0, 2), (0, 0, 0, 2, 0), (2, 2, 1, 0, 2))),
(57,2,((2, 0, 2, 2, 0), (0, 1, 1, 1, 0), (0, 1, 0, 0, 0), (0, 2, 2, 0, 1), (0, 0, 1, 0, 0))),
(58,8,((1, 0, 2, 1, 2), (1, 0, 0, 0, 0), (0, 0, 2, 0, 0), (0, 1, 1, 1, 0), (0, 2, 0, 0, 0))),
(59,14,((0, 0, 0, 1, 0), (0, 1, 0, 2, 1), (2, 2, 0, 2, 0), (0, 1, 0, 0, 0), (1, 0, 1, 1, 0))),
(60,14,((1, 0, 0, 0, 0), (2, 0, 2, 2, 0), (0, 0, 0, 2, 0), (0, 0, 2, 2, 2), (1, 1, 2, 2, 1))),
(61,14,((0, 2, 0, 0, 0), (2, 0, 1, 0, 2), (2, 1, 0, 2, 2), (2, 2, 1, 1, 2), (0, 0, 1, 1, 1))),
(62,14,((0, 0, 0, 0, 1), (0, 0, 0, 2, 0), (0, 2, 0, 0, 0), (0, 1, 1, 1, 0), (1, 0, 0, 0, 0))),
(63,19,((1, 1, 2, 2, 1), (2, 1, 2, 0, 2), (0, 0, 2, 0, 0), (1, 1, 1, 1, 2), (0, 0, 0, 0, 1))),
(64,14,((1, 1, 2, 2, 1), (0, 2, 2, 2, 0), (1, 2, 0, 2, 2), (1, 0, 1, 1, 0), (0, 1, 0, 0, 0))),
(65,14,((0, 0, 0, 0, 1), (2, 0, 2, 2, 0), (0, 1, 0, 2, 1), (0, 0, 1, 0, 0), (1, 1, 0, 1, 0))),
(66,2,((2, 0, 2, 2, 0), (0, 1, 0, 1, 1), (2, 1, 2, 0, 2), (1, 1, 2, 0, 1), (0, 1, 0, 0, 0))),
(67,11,((0, 0, 0, 1, 0), (0, 1, 1, 1, 0), (1, 0, 2, 1, 2), (2, 2, 1, 1, 1), (0, 0, 0, 0, 2))),
(68,1,((0, 1, 0, 1, 1), (1, 0, 2, 1, 2), (2, 2, 0, 2, 0), (1, 0, 1, 1, 0), (0, 0, 2, 0, 0)))
]
base=1
assert len(set(REPS))==len(REPS)
seen=set(REPS)
assert all(base<=i<base+len(allK) for i in seen)
for i,j,M in MAPS:
 assert base<=i<base+len(allK) and i not in seen and j in REPS
 assert len(M)==5 and all(len(r)==5 for r in M) and rank3(M)==5
 assert {norm(combine(M,v)) for v in allK[i-base]}==set(allK[j-base])
 seen.add(i)
assert seen==set(range(base,base+len(allK)))
print('verified all pointed cuts by explicit projective transports',len(allK),'representatives',REPS,flush=True)
