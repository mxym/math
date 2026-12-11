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

KIND=sys.argv[1]
p0=(0,0,0,0,0,1) if KIND=="Delta" else (0,0,0,1,1,1)
X,A,_=model(p0)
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



A=sorted(A);X=sorted(X);J=X[0]
maps=[(P,t) for P,t in maps if norm(V[P[IV[J]]])==J]
print(KIND,"stabilizer of omitted genuine point",len(maps),flush=True)
j=next(i for i,x in enumerate(p0) if x)
drop=lambda a:a[:j]+a[j+1:]
a0=next(x for x in Hill if not dot(p0,x) and norm(drop(x))==J)
AA={drop(scale(dot(p0,a),a)):a for a in Hill if dot(p0,a)}
F20=[q for q in P6 if dot(q,a0) and sum(dot(q,x)==0 for x in Hill)==20]
HI={tuple(i for i,u in enumerate(A) if not dot(q,AA[u])) for q in F20}
assert all(HI)
# Check every candidate map preserves the literal single-bank forbidden 20 masks.
for P,t in maps:
 PM=[A.index(V[vals[P[IV[a]]][t]]) for a in A]
 assert {tuple(sorted(PM[i] for i in w)) for w in HI}==HI
print(KIND,"necessary single bank clauses",len(HI),flush=True)

def addb(V,b):
 for j,x in enumerate(V):
  V[j]^=b;b&=x
  if not b:break
 else:assert not b
def geq(P,W,k):
 G=0
 for i in range(len(W)-1,-1,-1):
  if k>>i&1:P&=W[i]
  else:G|=P&W[i];P&=~W[i]
 return G|P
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

from collections import Counter
from itertools import combinations

def enum(hole_masks,k):
 f=(1<<36)-1
 def emit(T,F,k,M):
  if not M:
   for s in combinations(tuple(bits(F)),k):yield T|sum(1<<x for x in s)
   return
  if not k:return
  V=sorted((e&F for e in M),key=int.bit_count)
  if not V[0]:return
  taken=q=0
  for e in V:
   if not taken&e:taken|=e;q+=1
  if q>k:return
  p=V[0]
  while p:
   y=p&-p;p^=y;F^=y
   yield from emit(T|y,F,k-1,[w for w in M if not y&w])
 yield from emit(0,f,k,sorted(set(hole_masks),key=int.bit_count))
assert KIND=="Delta"
deln=int(sys.argv[2]);assert deln in (8,9,10)
HM=[sum(1<<x for x in e) for e in HI]
R0=list(enum(HM,7));assert len(set(R0))==len(R0)==12
tests={8:((22,25),(23,24),(24,23),(25,22)),9:((22,26),(23,25),(24,24),(25,23),(26,22)),10:((23,26),(24,25),(25,24),(26,23))}[deln]
mn=min(min(a,b) for a,b in tests)
print("N123 genuine Delta19 H48 streaming",deln,len(R0),flush=True)
I={a:i for i,a in enumerate(V)}
P=[[I[add(a,b)] for b in A] for a in A];Q=[[I[add(a,b,-1)] for b in A] for a in A]
old=set(range(243))-{v for e in Q for v in e}
KI=set(X)-{J}
witness={"D":[[114,219],[35,58],[13,26],[111,222],[117,234],[141,192],[100,173],[153,198],[101,172],[16,23],[92,181],[31,62],[91,182],[32,61],[126,225],[34,59],[144,207],[17,22],[138,195],[14,25]],"G":[[4,211],[32,61],[11,19],[15,21],[8,207],[86,169],[10,20],[12,24],[153,198],[33,57],[83,163],[134,229],[126,225],[117,234],[157,206],[121,242],[88,167],[34,59],[30,60],[82,164]]}
WIT=witness["D" if KIND=="Delta" else "G"]
assert len({i for P in WIT for i in P})==40 and all(i in old for P in WIT for i in P)
assert {norm(add(V[i],V[j],-1)) for i,j in WIT}==set(X)
oldpairs=[(i,j) for i,j in WIT if norm(add(V[i],V[j],-1)) in KI]
assert len({i for p in oldpairs for i in p})==2*len(oldpairs)==38
BASE=len(old)-len(oldpairs)
assert BASE==(21 if KIND=="Delta" else 23)
assert not find([V[i] for i in old],KI,22)
BASE=21
PP=[(i,j) for i,j in combinations(range(243),2) if norm(add(V[i],V[j],-1)) in KI]
def masks(R,T):
 U=[0]*243
 for i,a in enumerate(T):
  if not R>>i&1:
   for j,v in enumerate(a):U[v]|=1<<j
 return U

from itertools import islice
lo,hi=map(int,sys.argv[3:]) if len(sys.argv)>3 else (0,10**12)
def check(S,offset,cl):
 assert len(set(S))==len(S)
 F=(1<<len(S))-1
 qbits=[bytearray((len(S)+7)//8) for _ in A]
 for j,R in enumerate(S):
  for i in bits(R):qbits[i][j//8]|=1<<(j%8)
 BB=[int.from_bytes(x,'little') for x in qbits]
 del qbits
 for ix,R in enumerate(R0):
  U,W=masks(R,P),masks(R,Q);cache={0:F};VP=[0]*8;VN=[0]*8
  def lookup(U):
   if U in cache:return cache[U]
   if U.bit_count()>deln:return 0
   b=U&-U;v=BB[b.bit_length()-1]&lookup(U^b);cache[U]=v
   return v
  # Negative bound first, then use it to mask ALL later positive work.
  for i,w in enumerate(W):
   if i not in old:
    b=lookup(w)
    if b:addb(VN,b)
  F1=geq(F,VN,mn-BASE)
  if not F1:continue
  cl['negative upper']+=F1.bit_count()
  P1=[lookup(u)&F1 for u in U]
  for B in P1:
   if B:addb(VP,B)
  R1=geq(F1,VP,mn)
  if not R1:continue
  cl['both raw']+=R1.bit_count()
  match=[]
  for i,j in PP:
   Z=P1[i]&P1[j]&R1
   if Z:match.append((Z.bit_count(),i,j,Z))
  used=0
  for _,i,j,Z in sorted(match,reverse=True):
   q=(1<<i)|(1<<j)
   if q&used:continue
   used|=q
   for w,v in enumerate(VP):
    VP[w]^=Z;Z&=~v
    if not Z:break
   assert not Z
 
  for Xn,Yn in tests:
   R2=geq(geq(R1,VP,Xn),VN,Yn-BASE)
   cl['dir']+=R2.bit_count()
   for si in bits(R2):
    H0=[V[k] for k,U in enumerate(P1) if U>>si&1]
    H1=[V[k] for k,U in enumerate(W) if lookup(U)>>si&1]
    if find(H0,KI,Xn) and find(H1,KI,Yn):
     print("N123 both physical sides remain",deln,ix,offset+si,Xn,Yn,len(H0),len(H1),list(bits(R)),list(bits(S[si])),flush=True);raise SystemExit(2)
  if (ix+1)%100==0:print("N123 ordinary K19 H48 mixed progress",KIND,deln,ix+1,cl,flush=True)
 
rows=enum(HM,deln)
assert 0<=lo<hi
rows=islice(rows,lo,hi)
cl=Counter();position=lo
while S:=list(islice(rows,60000)):
 check(S,position,cl);position+=len(S)
 if position%300000==0:print("N123 exact stream progress",deln,position,cl,flush=True)
if lo==0 and hi>=10**12 and deln<=9:assert position=={8:137084,9:6953764}[deln]
print("N123 exact stream finish",deln,lo,position,cl,flush=True)
