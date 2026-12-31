#!/usr/bin/env python3
from itertools import combinations,permutations,product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from collections import Counter
P=Path(__file__).resolve().parent
def inv(M):
 n=len(M);A=[[x%7 for x in row]+[int(i==j)for j in range(n)]for i,row in enumerate(M)];det=1
 for j in range(n):
  k=next((i for i in range(j,n)if A[i][j]),None)
  if k is None:return (),0
  if k!=j:A[j],A[k]=A[k],A[j];det=-det
  det=det*A[j][j]%7;t=pow(A[j][j],-1,7)
  A[j]=[x*t%7 for x in A[j]]
  for k in range(n):
   if k!=j and A[k][j]:f=A[k][j];A[k]=[(x-f*y)%7 for x,y in zip(A[k],A[j])]
 return [r[n:]for r in A],det%7
def orbs(k):
 E=list(combinations(range(1,k),2));seen=set()
 for b in range(1<<len(E)):
  if b in seen:continue
  M=[[2*(i!=j) for i in range(k)]for j in range(k)]
  for a,(i,j)in enumerate(E):
   if b>>a&1:M[i][j]=M[j][i]=-2
  O=set()
  for p in permutations(range(k)):
   a=M[p[0]]
   O.add(sum((a[p[i]]*a[p[j]]*M[p[i]][p[j]]<0)<<l for l,(i,j) in enumerate(E)))
  assert b in O and not O&seen;seen|=O
  yield b,len(O),M
def ip(a,b):return sum(x*y for x,y in zip(a,b))%7
def boards(M,n):
 k=len(M);mx=4
 for r in range(min(6,k),3,-1):
  for Q in combinations(range(k),r):
   G=[[M[i][j]for j in Q]for i in Q];I,d=inv(G)
   if I:break
  if I:break
 assert I
 R=sorted(set(range(k))-set(Q))
 def gi(s):return tuple(ip(s,row)for row in I)
 U=[[M[i][j]for j in Q]for i in R]
 if any((M[i][j]-ip(gi(U[p]),U[q]))%7 for p,i in enumerate(R)for q,j in enumerate(R)):return
 ed=6-r;D=pow(d,-1,7)
 if ed==0 and d not in(1,2,4):return
 assert ed<=2 and len(R)<=1
 lam=()if ed==0 else ((D,)if ed==1 else (1,D))
 W=list(product(range(7),repeat=ed))
 def twist(z):return tuple(x*l%7 for x,l in zip(z,lam))
 def quad(z):return ip(twist(z),z)
 zero=(0,)*ed;roots=[zero]
 if R and ed==2:
  w=next((z for z in W if z!=zero and not quad(z)),None)
  if w:roots.append(w)
 for root in roots:
  C=[]
  for s in product((2,5,1,6),repeat=r):
   if s[0]not in(2,1):continue
   x=gi(s);u=[0]*k
   for i,v in zip(Q,s):u[i]=v
   for z in W:
    if (ip(s,x)+quad(z))%7:continue
    for j,rr in enumerate(R):u[rr]=(ip(U[j],x)+ip(twist(root),z))%7
    if any(v not in (1,2,5,6)for v in u):continue
    h=sum((a in(1,6))<<i for i,a in enumerate(u))
    if h.bit_count()<=mx:C.append((s+twist(z),x+z,h))
  m=len(C);rows=[]
  def signed(a):return (0,4,1,0,0,-1,-4)[a%7]
  data=[]
  for row in M:data.append(' '.join(str(x//2) for x in row))
  for i,(s,x,h)in enumerate(C):
   u=[0]*k
   for j,g in enumerate(Q):u[g]=s[j]
   for j,g in enumerate(R):u[g]=(ip(U[j],x[:r])+ip(root,s[r:]))%7
   vs=[signed(v)for v in u]+[0 if i==j else signed(ip(s,p[1]))for j,p in enumerate(C)]
   data.append(' '.join(map(str,vs)))
  yield m,' '.join(str(p[2])for p in C),data,root
