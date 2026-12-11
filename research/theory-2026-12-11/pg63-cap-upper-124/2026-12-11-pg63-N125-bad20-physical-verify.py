#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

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

from math import comb
src=[
("G6", "10000111012021201210 01000110110212021201 00100101101122001122 00010011100000111111 00001000011111111111"),
("G4", "10000111012021201211 01000110110212021202 00100101101122001120 00010011100000111112 00001000011111111111"),
("G5", "10000111012021201100 01000110110212021010 00100101101122001222 00010011100000111112 00001000011111111111"),
("G7", "10000111012021202212 01000110110212022122 00100101101122001002 00010011100000111222 00001000011111111111"),
("G3", "10000111012021110100 01000110110212101010 00100101101122122112 00010011100000111222 00001000011111111111"),
("G8", "10000111012022011100 01000110110210210210 00100101101120012012 00010011100001111222 00001000011111111111"),
("G2", "10000111211201012112 01000110110112010201 00100101101100221122 00010011100011112222 00001000011111111111"),
]
V=list(product(range(3),repeat=4));N=len(V);IX={v:i for i,v in enumerate(V)}
FULL=(1<<N)-1; P5=projective(list(product(range(3),repeat=5)))
S=[[IX[add(a,b)] for b in V] for a in V]
D=[[IX[add(a,b,-1)] for b in V] for a in V]
T=[[1<<IX[scale(2,add(a,b))] for b in V] for a in V]
NEG=[IX[scale(2,a)] for a in V]
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1
def tails(label,coords,tot=28):
 K=[norm(tuple(map(int,col))) for col in zip(*coords.split())]
 assert len(K)==20 and cap(K)
 D0=Counter(sum(dot(p,a)==0 for a in K) for p in P5)
 m=max(D0);assert m in (9,10)
 p=next(p for p in P5 if sum(dot(p,a)==0 for a in K)==m)
 k=next(i for i,c in enumerate(p) if c)
 strip=lambda a:a[:k]+a[k+1:]
 J={norm(strip(a)) for a in K if not dot(p,a)}
 A=sorted(IX[strip(scale(dot(p,a),a))] for a in K if dot(p,a))
 assert len(J)==m and len(A)==20-m
 E=[sum(1<<j for j,b in enumerate(V) if a!=b and norm(add(a,b,-1)) not in J) for a in V]
 def coloring(P):
  U=[];C=[];c=0
  while P:
   c+=1;S=P
   while S:
    b=S&-S;i=b.bit_length()-1;P^=b;S&=~(b|E[i])
    U.append(i);C.append(c)
  return U,C
 def aps(P,L,k,cb):
  if not k:cb(L);return
  if P.bit_count()<k:return
  U,C=coloring(P)
  for z,j in zip(reversed(U),reversed(C)):
   if j<k:return
   P^=1<<z;ban=0
   for x in L:ban|=T[x][z]
   aps(P&E[z]&~ban,L+[z],k-1,cb)
 B={j:set() for j in range((tot+2)//3,21-m)}
 def out(l):
  c=min(tuple(sorted(D[x][a] for x in l)) for a in l)
  B[len(l)].add(c)
 for b in B:aps(E[0],[0],b-1,out)
 print(label,'J',m,'solids',sorted(D0.items()),'B types',[(x,len(z)) for x,z in B.items()],flush=True)
 F={};stats=Counter()
 for size,BB in B.items():
  for L in BB:
   P=FULL;Q=FULL
   for a in A:
    for b in L:P&=~(1<<S[a][b]);Q&=~(1<<D[a][b])
   Bcomp=[sum(1<<y for y in {NEG[S[a][u]] for a in A}|{S[b][u] for b in L}) for u in range(81)]
   for Cn in range((tot+1-size)//2,min(tot-size,size)+1):
    Dn=tot-size-Cn
    assert 0<=Dn<=Cn<=size
    def Cgot(C):
     stats['C app '+str((size,Cn,Dn))]+=1
     J=Q
     for x in C:J&=~Bcomp[x]
     if J.bit_count()<Dn:return
     stats['D domain '+str((size,Cn,Dn))]+=1
     def Dgot(D0):
      stats['D cap '+str((size,Cn,Dn))]+=1
      U=tuple(sorted([4*x for x in L]+[4*x+1 for x in C]+[4*NEG[x]+2 for x in D0]))
      F[U]=1
     aps(J,[],Dn,Dgot)
    def shared(P0,Q0,L0,k):
     if Q0.bit_count()<Dn or P0.bit_count()<k:return
     if not k:Cgot(L0);return
     U,R=coloring(P0)
     for u,c in zip(reversed(U),reversed(R)):
      if c<k:return
      P0^=1<<u
      d=Q0&~Bcomp[u]
      if d.bit_count()<Dn:continue
      t=0
      for z in L0:t|=T[u][z]
      shared(P0&E[u]&~t,d,L0+[u],k-1)
    shared(P,Q,[],Cn)
 print(label,'H'+str(20+tot)+' normalized',len(F),'stats',dict(stats),flush=True)
 return J,A,sorted(F)

def checked_pair(label,coords,F,F2,targets):
 X=[norm(tuple(map(int,col))) for col in zip(*coords.split())]
 q=max(P5,key=lambda p:sum(dot(p,a)==0 for a in X))
 j=next(i for i,c in enumerate(q) if c)
 K={norm(a[:j]+a[j+1:]+(dot(a,q),)) for a in X}
 V5=list(product(range(3),repeat=5));I5={v:i for i,v in enumerate(V5)};FF=(1<<243)-1
 decode=lambda r:V[r>>2]+(r&3,)
 G=[[I5[add(a,b)] for b in V5] for a in V5]
 H=[[I5[add(a,b,-1)] for b in V5] for a in V5]
 D=[tuple(I5[decode(a)] for a in L) for L in F]
 D2=[tuple(I5[decode(a)] for a in L) for L in F2]

 pref=Counter();su=[];d0={}
 EE=[sum(1<<j for j,b in enumerate(V5) if a!=b and norm(add(a,b,-1)) not in K) for a in V5]
 T=[[1<<I5[scale(2,add(a,b))] for b in V5] for a in V5]
 def color(P):
  no=[];cols=[];k=0
  while P:
   k+=1;U=P
   while U:
    b=U&-U;j=b.bit_length()-1;P^=b;U&=~(b|EE[j])
    no.append(j);cols.append(k)
  return no,cols
 def dfs(P,S,k):
  if k==0:return tuple(S)
  if P.bit_count()<k:return
  no,cols=color(P)
  for j,c in zip(reversed(no),reversed(cols)):
   if c<k:return
   P^=1<<j;x=0
   for i in S:x|=T[i][j]
   v=dfs(P&EE[j]&~x,S+[j],k-1)
   if v is not None:return v
 def capok(mask,k):
  z=(mask,k)
  if z not in d0:d0[z]=dfs(mask,[],k)
  return d0[z]
 def mk(R,B):
  return [sum(1<<R[a][b] for b in B) for a in range(243)]
 PM=[mk(G,B) for B in D2]; QM=[mk(H,B) for B in D2]
 for i,A in enumerate(D):
  for j in range(i+1 if F2 is F else len(D2)):
   p=PM[j];q=QM[j];X=Y=0
   for v in A:X|=p[v];Y|=q[v]
   P0=FF^X;P1=FF^Y
   p0,p1=P0.bit_count(),P1.bit_count();raw=tuple(sorted((p0,p1)))
   pref[raw]+=1
   if raw[0]<min(min(x) for x in targets) or sum(raw)<sum(targets[0]):continue
   for k,l in targets:
    if p0<k or p1<l:continue
    C=capok(P0,k)
    if C is not None:
     D0=capok(P1,l)
     if D0 is not None:
      su.append((i,j,p0,p1,k,l,C,D0))
      if len(su)<=3:print('N126 independent pair survivor',label,su[-1],flush=True)
   if i%100==99 and j==0:print('N126 graph progress',label,i,len(d0),len(su),flush=True)
 print('BAD20 PAIR',label,'raw pair hist',dict(pref),'checked hole graphs',len(d0),'passing both',len(su),flush=True)
 assert not su, (label,targets,su[:2])
 print('N129 potential survivors',su[:2],flush=True)



from sys import argv
label0=argv[1]
for label,coords in src:
 if label!=label0:continue
 J,A,F=tails(label,coords,27)
 if label in ('G2','G4'):
  J,A,R=tails(label,coords,28)
  assert len(R)=={'G2':30,'G4':2}[label]
  checked_pair(label,coords,R,R,tuple((k,49-k) for k in range(21,29)))
  checked_pair(label,coords,R,F,((23,27),(24,26),(25,25),(26,24),(27,23)))
  J,A,T26=tails(label,coords,26)
  checked_pair(label,coords,R,T26,((25,26),(26,25)))
 if F:
  checked_pair(label,coords,F,F,((24,27),(25,26),(26,25),(27,24)))
  if label not in ('G2','G4'):J,A,T26=tails(label,coords,26)
  checked_pair(label,coords,F,T26,((26,26),))
print('N126 bad20 actual charts finished for',label0,flush=True)
