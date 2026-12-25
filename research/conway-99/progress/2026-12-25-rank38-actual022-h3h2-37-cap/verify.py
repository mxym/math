#!/usr/bin/env python3
"""13 exact signed integer cuts for graph boards, then exact finite stock charges."""
import json,sys
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here))
import centers,roots
old=[(1,1,1,2),(1,1,2,1),(1,1,2,2),(1,1,3,1),(1,1,3,2),(1,2,1,1),(1,2,1,2),(1,2,2,1),(1,2,2,2),(1,2,3,1),(1,2,3,2),(1,3,1,1),(1,3,2,1),(1,3,3,1),(2,2,1,1),(2,2,1,2),(2,2,2,1),(2,2,2,2),(2,3,2,1)]
expect={(1,2,1,1):(0,),(1,2,1,2):(-1,1),(1,2,2,1):(-1,0,1),(1,2,2,2):(-1,1),(1,2,3,1):(-1,0,1),(2,2,1,1):(-1,),(2,2,1,2):(-1,),(2,2,2,1):(-1,),(2,2,2,2):(-1,)}
def bound(A,b):
 n=int(np.max(np.abs(A)));d=int(np.max(np.abs(b)))
 assert max(n,d)*9*10**9*A.shape[0] < 2**63
def cuts():
 data=json.loads((here/'cuts.json').read_text())
 X=np.array(data['centers'],np.int64)
 assert len(X)==11 and len(data['roots'])==2 and max(np.abs(X.ravel()))<9*10**9
 A=centers.signed(8);assert A.shape==(240,1190)
 bound(A,np.zeros(240));assert min((X@A).ravel())>=0
 stage=[];alive=[];m1=m2=None;invalid=0
 for q in old:
  c=(8,*q)
  for z,k in ((0,0),(0,1),(1,0),(1,1),(1,-1)):
   b=centers.rhs_(c,z,k)
   if b is None:invalid+=1;continue
   bound(A,b);a=int(min(X@b))
   if a<0:m1=min(-a,m1) if m1 is not None else -a
   else:stage.append((c,z,k))
 assert len(stage)==18
 R={}
 for cs,r in data['roots']:
  c=tuple(cs);j=np.array(r,dtype=np.int64);assert max(abs(j))<9*10**9
  A,b=roots.setup(c,1)
  bound(A,b);assert min(j@A)>=0
  R.setdefault(c,[]).append(j)
 for c,z,k in stage:
  assert z==1
  if c not in R:alive.append((c,z,k));continue
  A,b=roots.setup(c,int(bool(k)));bound(A,b)
  a=min(int(x@b) for x in R[c])
  if a<0:m2=min(-a,m2) if m2 is not None else -a
  else:alive.append((c,z,k))
 assert set(alive)=={((8,*q),1,k) for q,ks in expect.items() for k in ks}
 assert len(alive)==15
 return m1,m2,invalid
def pm(L):
 if not L:yield [];return
 u,*T=L
 yield from pm(T)
 for j,v in enumerate(T):
  for M in pm(T[:j]+T[j+1:]):yield [(u,v)]+M
def beta(m,n):
 if n==0:return 0 if m==0 else 10**9
 q,r=divmod(m,n);return n*comb(q,2)+r*q
def price():
 best=[0]*9
 for a in combinations_with_replacement(range(4),8):
  if sum(a)!=7:continue
  z=a.count(0);N=list(range(z,8))
  for M in pm(N):
   U={i for e in M for i in e};v=0
   for i,j in M:
    if 2 not in (a[i],a[j]) or 3 in (a[i],a[j]):continue
    for q in N:
     if q==i or q==j:continue
     if a[q]==2 and q not in U:v+=5
     else:v+=int(a[i]==2)+int(a[j]==2)
   best[z]=max(best[z],v)
 assert best==[0,0,4,7,10,2,0,0,0]
 caps=[]
 for H in range(12):
  n=11-H;scores=[0]
  for zz in combinations_with_replacement(range(1,min(8,n)+1),H):
   if sum(comb(z,2) for z in zz)>2*comb(n,2):continue
   if beta(sum(zz),n)+2*beta(3*H,11)>2*comb(H,2):continue
   scores.append(sum(best[z] for z in zz))
  caps.append(max(scores))
 assert caps==[0,10,20,30,37,35,33,31,24,8,0,0]
 assert 384*37==14208 and 17441-14208==3233
 return best,caps
if __name__=='__main__':
 print('PASS: 19 root charts / 95 orbit refinements -> 18 -> 15 exact remaining signed charts on nine root heights; positive integer margins and negative-cardinality cases',cuts())
 print('PASS: local and whole-axis actual source budgets',price(),'total <=14208, at least 3233 physical short pairs elsewhere.')
