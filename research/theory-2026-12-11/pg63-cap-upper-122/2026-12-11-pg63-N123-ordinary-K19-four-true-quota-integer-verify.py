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


import numpy as np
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
patterns=[(11,10,7),(11,9,8),(10,10,8),(10,9,9)]
import numpy as np
def RREF(rows):
 for piv in combinations(range(5),rows):
  allowed=[(i,j) for i,p in enumerate(piv) for j in range(p+1,5) if j not in piv]
  for fs in product(range(3),repeat=len(allowed)):
   M=np.zeros((rows,5),dtype=np.int16)
   for i,p in enumerate(piv):M[i,p]=1
   for (i,j),x in zip(allowed,fs):M[i,j]=x
   yield M
AID=[IV[a] for a in A]; XID=[IV[x] for x in X if x!=J]; SI=range(243)
VV=np.array(V,dtype=np.int16)
class Slices:
 def __init__(self,d):
  self.d=d;self.n=3**d
  mats=np.array(list(RREF(d)))
  assert len(mats)==1210
  self.pr=(((mats @ VV.T) % 3).transpose(0,2,1) @ np.array([3**(d-1-i) for i in range(d)])).astype(np.int16)
  self.m=len(mats)
  self.orig=self.pr[:,AID]
  self.K=np.count_nonzero(self.pr[:,XID]==0,1)
  one=np.zeros((self.m,self.n),dtype=np.int16)
  for i in range(36):np.add.at(one,(np.arange(self.m),self.orig[:,i]),1)
  self.one=one
  self.s2=np.arange(self.n); Z=list(product(range(3),repeat=d)); I={z:i for i,z in enumerate(Z)}
  self.s2=np.array([I[scale(2,z)] for z in Z])
  self.sums=np.array([[I[add(s,t)] for t in Z] for s in Z])
  self.sub=np.array([[I[add(s,t,-1)] for t in Z] for s in Z])
  self.tally=one[:,:,None]+one[:,None,:]+self.K[:,None,None]
 def clauses(self,q,sg,thr):
  A2=self.pr[:,[IV[add(V[q],a,sg)] for a in A]]
  d=self.sub[None,:,:]-0*self.pr[:,q,None,None]
  tran=self.sub[self.sums[None,:,:],self.pr[:,q,None,None]]
  if sg==2:tran=self.s2[tran]
  tally=self.tally+self.one[np.arange(self.m)[:,None,None],tran]
  ix,jx,kx=np.where(tally>=thr)
  out=set()
  for i,j,k in zip(ix,jx,kx):
   row=tuple(int(b) for b in np.flatnonzero(self.orig[i]==j)) + tuple(int(36+b) for b in np.flatnonzero(self.orig[i]==k))+tuple(int(72+b) for b in np.flatnonzero(A2[i]==self.sums[j,k]))
   m=len(row)+int(self.K[i])
   assert m==tally[i,j,k]
   out.add((m-thr+1,row))
  return sorted(out)
if sys.argv[2]=='extra11':S2=Slices(2);S3=Slices(3)
def addclause(q,sg):
 return Slices.clauses(S3,q,sg,9)+Slices.clauses(S2,q,sg,20)
I={v:i for i,v in enumerate(A)}

from pathlib import Path
import struct,base64,zlib
assert KIND in {'Delta','Gamma'}
mode=sys.argv[2];assert mode in {'base','extra11'} and (KIND=='Delta' or mode=='base')
extraQ={40,41,43,44,112,113,115,116,120,123,132}
expected=lambda sg,q: (KIND=='Gamma' or ((sg==2 and q in extraQ)==(mode=='extra11')))
raw=zlib.decompress(base64.b64decode(''.join(Path(f).read_text().strip() for f in sys.argv[3:])))
W={}
pos=0
while pos<len(raw):
 sg,q,c0,c1,c2,wn,g0,g1,g2=struct.unpack_from('<5BH3I',raw,pos);pos+=19
 key=(sg,q,(c0,c1,c2));assert key not in W
 row=[struct.unpack_from('<HI',raw,pos+6*i) for i in range(wn)];pos+=6*wn
 assert 0<wn and all(w>0 for i,w in row) and len({i for i,w in row})==wn
 W[key]=((g0,g1,g2),row)
assert pos==len(raw)
done=[];todo=[];real=set()
for sg in (1,2):
 covered=set();o=[]
 for q in range(243):
  if q in covered:continue
  V0={vals[P[q]][IV[scale(2-sg,V[t])]] for P,t in maps}
  assert q in V0 and not covered&V0
  covered|=V0;o.append(q)
 assert len(covered)==243
 for q in o:
  if not expected(sg,q):continue
  real.update((sg,q,c) for c in patterns)
  if not any((sg,q,c) in W for c in patterns):
   todo.extend((sg,q,c) for c in patterns);continue
  u=V[q]
  T=[(1,(a,36+b,72+I[z])) for a,x in enumerate(A) for b,y in enumerate(A) if (z:=scale(sg,add(add(x,y),u,-1))) in I]
  T += [(1,tuple(36*a+j for j in Q)) for a in range(3) for Q in sorted(HI)]
  if mode=='extra11':T+=addclause(q,sg)
  assert all(1<=n<=len(w) and len(set(w))==len(w) for n,w in T)
  for c in patterns:
   if (sg,q,c) not in W:
    todo.append((sg,q,c));continue
   g,row=W[sg,q,c]
   U=[0]*108
   m=0
   for i,w in row:
    assert 0<=i<len(T)
    M,Xi=T[i]
    m+=w*M
    for v in Xi:U[v]+=w
   m-=sum(a*b for a,b in zip(g,c))
   m-=sum(max(0,w-g[i//36]) for i,w in enumerate(U))
   assert m>0,(sg,q,c,m)
   done.append(m)
assert set(W)==real and not todo and len(done)==len(real)=={('Delta','base'):292,('Delta','extra11'):44,('Gamma','base'):128}[KIND,mode]
print("N123 exact three-bank higher-dimensional cuts",KIND,len(done),"of",len(real),"minimum integer margin",min(done,default=0),"remaining",todo,flush=True)
