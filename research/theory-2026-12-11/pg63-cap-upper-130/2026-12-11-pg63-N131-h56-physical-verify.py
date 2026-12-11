#!/usr/bin/env python3
"""N=131, exact H56/47 double-bank obstruction, fixed intact Delta20. Stdlib.
Run python FILE D [lo hi] with one-based inclusive range. No -O.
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

def solve(ty):
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A0,U=model(p)
 K0=X
 Q=projective(V)
 z=next(p for p in Q if sum(dot(p,a)==0 for a in K0)==8)
 j=next(i for i,c in enumerate(z) if c)
 strip=lambda a:a[:j]+a[j+1:]
 J={norm(strip(a)) for a in K0 if not dot(z,a)}
 V4=list(product(range(3),repeat=4));N=len(V4);IX={a:i for i,a in enumerate(V4)}
 ADD=[[IX[add(a,b)] for b in V4] for a in V4]
 NEG=[IX[scale(2,a)] for a in V4]
 SUB=[[ADD[i][NEG[j]] for j in range(N)] for i in range(N)]
 THIRD=[[1<<NEG[ADD[i][j]] for j in range(N)] for i in range(N)]
 FULL=(1<<N)-1
 E=[FULL^((1<<i)|sum(1<<ADD[i][IX[d]]|1<<ADD[i][IX[scale(2,d)]] for d in J)) for i in range(N)]
 A=tuple(sorted(IX[strip(scale(dot(z,a),a))] for a in K0 if dot(z,a)))
 assert len(A)==12 and len(J)==8
 C0={norm(a+(0,)) for a in J}|{norm(V4[a]+(1,)) for a in A}
 assert cap(list(C0)) and len(C0)==20
 p5=projective(list(product(range(3),repeat=5)))
 assert rank3(quadratic_rows(K0))==14
 def color(P):
  ns=[];cs=[];k=0
  while P:
   k+=1;U=P
   while U:
    b=U&-U;j=b.bit_length()-1;P^=b;U&=~(b|E[j]);ns.append(j);cs.append(k)
  return ns,cs
 def affind(P,k,L,emit):
  if k==0:
   emit(L);return
  if P.bit_count()<k:return
  ns,cs=color(P)
  for i,c in zip(reversed(ns),reversed(cs)):
   if c<k:return
   P^=1<<i;bad=0
   for x in L:bad|=THIRD[x][i]
   affind(P&E[i]&~bad,k-1,L+[i],emit)
 def can(B):return min(tuple(sorted(ADD[NEG[x]][y] for y in B)) for x in B)
 B0={k:set() for k in (9,10,11,12)}
 for k in B0:affind(E[0],k-1,[0],lambda L:B0[k].add(can(L)))
 assert [len(B) for B in B0.values()]==[80832,26220,6272,984]
 print(ty,'fixed K20',sorted(C0),'B classes',[len(B) for B in B0.values()],flush=True)
 from collections import Counter
 from itertools import combinations_with_replacement
 V5=[v+(s,) for v in V4 for s in range(3)];I5={v:i for i,v in enumerate(V5)}
 cut=[]
 for y in projective(V5):
  nn=19-sum(dot(y,a)==0 for a in C0)
  if nn>19:continue
  Z=[0,0,0]
  for q,a in enumerate(V5):Z[dot(y,a)]|=1<<q
  cut.extend((v,nn) for v in Z)
 cut=[]
 U5=projective(V5);IX0={a:i for i,a in enumerate(U5)};SS=[]
 for i,a in enumerate(U5):
  for j in range(i+1,len(U5)):
   b=U5[j]
   if j>=min(IX0[norm(add(a,b))],IX0[norm(add(a,b,-1))]):continue
   nn=8-sum(dot(a,v)==0 and dot(b,v)==0 for v in C0)
   H=[0]*9
   for r,y in enumerate(V5):H[3*dot(a,y)+dot(b,y)]|=1<<r
   SS.extend((v,nn) for v in H)
 SS.sort(key=lambda p:p[1])
 assert len(SS)==10890
 print('solid masks',len(SS),flush=True)
 Base=[strip(a)+(dot(z,a),) for a in A0]

 FULL5=(1<<243)-1
 BP=[sum(1<<I5[add(a,v)] for a in Base) for v in V5]
 BM=[sum(1<<I5[add(a,v,-1)] for a in Base) for v in V5]
 def ok(P,Q):
  a=P.bit_count();b=Q.bit_count()
  return min(a,b)>=21 and (min(a,b)>=24 or max(a,b)>=27) and a+b>=48
 F=set();ct=Counter();lit0=0
 for r,W in B0.items():
  for B in sorted(W):
   lit0+=1
   if not lo<=lit0<=hi:continue
   if lit0%2000==0:print(ty,'B progress',lit0,'tail',len(F),'raw',ct['tail exact'],flush=True)
   WB=sum(1<<(3*x) for x in B)
   Pos=FULL5;Neg=FULL5
   for x in B:Pos&=~BP[3*x];Neg&=~BM[3*x]
   if not ok(Pos,Neg):continue
   ct['B raw']+=1
   X0,Y0=FULL,FULL
   for a in A:
    for b in B:
     X0&=~(1<<ADD[a][b]);Y0&=~(1<<SUB[a][b])
   dban=[sum(1<<v for v in {NEG[ADD[a][u]] for a in A}|{ADD[b][u] for b in B}) for u in range(N)]
   for s in range((28-r)//2,min(r,27-r)+1):
    t=27-r-s
    if t<0:continue
    def both(P,D,k,C,Pos,Neg):
     ct['nodes']+=1
     if D.bit_count()<t:return
     if not k:
      ct['near']+=1

      W0=WB|sum(1<<(3*x+1) for x in C)
      def last(D,k,L,P,N0):
       ct['D nodes']+=1
       if not k:
        ct['complete raw']+=1
        T=W0|sum(1<<(3*NEG[x]+2) for x in L)
        if all((T&v).bit_count()<=q for v,q in SS):
         F.add(T)
         Y,Z=sorted(([V5[i] for i in bits(W)] for W in (P,N0)),key=len)
         if len(Y)>=24 and find(Y,C0,24) and find(Z,C0,24):
          ct['physical 24,24']+=1
          print('H56/47 PHYSICAL 24,24',ty,sorted(bits(T)),len(Y),len(Z),flush=True)
         if (len(Z)>=27 and find(Y,C0,21) and find(Z,C0,27)) or (len(Y)>=27 and find(Z,C0,21) and find(Y,C0,27)):
          ct['physical 21,27']+=1
          print('H56/47 PHYSICAL 21,27',ty,sorted(bits(T)),len(Y),len(Z),flush=True)
        return
       if D.bit_count()<k:return
       ns,cs=color(D)
       for i,j in zip(reversed(ns),reversed(cs)):
        if j<k:return
        D^=1<<i
        a=3*NEG[i]+2
        p=P&~BP[a];n=N0&~BM[a]
        if not ok(p,n):continue
        bad=0
        for x in L:bad|=THIRD[i][x]
        last(D&E[i]&~bad,k-1,L+[i],p,n)
      last(D,t,[],Pos,Neg)
      return
     if P.bit_count()<k:return
     ns,cs=color(P)
     for i,e in zip(reversed(ns),reversed(cs)):
      if e<k:return
      P^=1<<i;db=D&~dban[i]
      if db.bit_count()<t:continue
      bad=0
      for x in C:bad|=THIRD[i][x]
      p=Pos&~BP[3*i+1];n=Neg&~BM[3*i+1]
      if not ok(p,n):continue
      both(P&E[i]&~bad,db,k-1,C+[i],p,n)
    both(X0,Y0,s,[],Pos,Neg)
 print(ty,'47 tail raw exact',len(F),ct,flush=True)

 assert not ct['physical 24,24'] and not ct['physical 21,27']
 assert lit0==114308
 print('N131 H56 H47 exhaustive raw FINISH',ty,len(F),ct,flush=True)
import sys
assert sys.argv[1]=='D'
lo,hi=map(int,sys.argv[2:]) if len(sys.argv)>2 else (1,10**9)
solve(sys.argv[1])
