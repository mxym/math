#!/usr/bin/env python3
# Python stdlib, run without -O. Exact small-geometry verifier.

from itertools import product
V=list(product(range(3),repeat=4))
pro=lambda v: next((x for x in v if x),0)==1
P=[v for v in V if pro(v)]; I={v:i for i,v in enumerate(P)}
N=len(P); FU=(1<<N)-1; assert N==40
F=[[0]*N for _ in P]
for i,p in enumerate(P):
 for j,q in enumerate(P[:i]):
  for d in (1,2):
   u=tuple((a+d*b)%3 for a,b in zip(p,q))
   if not pro(u):u=tuple(-x%3 for x in u)
   F[i][j]|=1<<I[u]
  F[j][i]=F[i][j]
cnt=0
def search(W,L,k):
 global cnt
 for_stack=[]
 if k==0:
  # unique projective extension not restricted to the selection order
  U=FU
  for i,p in enumerate(L):
   U&=~(1<<p)
   for q in L[:i]:U&=~F[p][q]
  assert U.bit_count()==1
  cnt+=1
  return
 while W.bit_count()>=k:
  b=W&-W;W^=b;p=b.bit_length()-1;W2=W
  for q in L:W2&=~F[p][q]
  search(W2,L+[p],k-1)
search(FU,[],9)
assert cnt==84240
print('Projective 9-cap enumeration:',cnt,flush=True)

from itertools import product,combinations
V=list(product(range(3),repeat=4)); N=len(V); IX={a:i for i,a in enumerate(V)}; FULL=(1<<N)-1
def add(a,b,s=1):return tuple((x+s*y)%3 for x,y in zip(a,b))
def neg(a):return tuple(-x%3 for x in a)
def pro(a):return next(x for x in a if x)==1
def norm(a):return a if pro(a) else neg(a)
J=[a for a in V if any(a) and pro(a) and (a[0]*a[1]+a[2]*a[2]+a[3]*a[3])%3==0 and a!=(1,0,0,0)]
assert len(J)==9
ADD=[[IX[add(a,b)] for b in V] for a in V]
NEG=[IX[neg(a)] for a in V]
SUB=[[ADD[i][NEG[j]] for j in range(N)] for i in range(N)]
THIRD=[[1<<NEG[ADD[i][j]] for j in range(N)] for i in range(N)]
E=[FULL^((1<<i)|sum(1<<ADD[i][IX[d]]|1<<ADD[i][IX[neg(d)]] for d in J)) for i in range(N)]
V4=[a for a in V if any(a) and pro(a)]
def bits(s):
 while s:
  b=s&-s; s^=b
  yield b.bit_length()-1
TRANSL=[a for a in range(N)]
def can_rep(L):return min(tuple(sorted(ADD[NEG[i]][j] for j in L)) for i in L)
sol=set(); ext9=set()
hist={}
def color(P):
 nodes=[]; cols=[]
 c=0
 while P:
  c+=1; D=P
  while D:
   b=D&-D; z=b.bit_length()-1; P^=b; D&=~(b|E[z])
   nodes.append(z);cols.append(c)
 return nodes,cols
calls=0
def visit(P,L,k):
 global calls
 calls+=1
 if k==0:
  can=can_rep(L)
  sol.add(can)
  return
 if P.bit_count()<k:return
 nodes,cols=color(P)
 for z,c in zip(reversed(nodes),reversed(cols)):
  if c<k:return
  b=1<<z
  if not P&b:raise AssertionError
  P^=b
  bad=0
  for a in L:bad|=THIRD[z][a]
  visit(P&E[z]&~bad,L+[z],k-1)
def cp(L):
 dirs={norm(V[SUB[a][b]]) for a,b in combinations(L,2)}
 Jblock=set(J)
 for a,b in combinations(J,2):
  for s in (1,2):Jblock.add(norm(add(a,b,s)))
 if len(Jblock|dirs)!=40:return False
 U=FULL
 for i in L:U&=E[i]
 for i,j in combinations(L,2):U&=~THIRD[i][j]
 return U==0
visit(E[0],[0],9)
assert len(sol)==3682
print('J',J,'calls',calls,'translation-normalized 10-sets',len(sol),'complete19',sum(map(cp,sol)),flush=True)
complete=[L for L in sorted(sol) if cp(L)]
assert len(complete)==354
from collections import Counter

def q(v):return (v[0]*v[1]+v[2]*v[2]+v[3]*v[3])%3
def pol(u,v):return (u[0]*v[1]+u[1]*v[0]+2*(u[2]*v[2]+u[3]*v[3]))%3
scale=lambda s,v:tuple(s*x%3 for x in v)
Ms=[]
for v0 in [(1,0,0,0),(2,0,0,0)]:
 for c in [1,2]:
  for v1 in V:
   if q(v1)!=0 or pol(v0,v1)!=c:continue
   U=[u for u in V if not pol(u,v0) and not pol(u,v1) and q(u)==c]
   for v2 in U:
    for v3 in U:
     if pol(v2,v3)!=0:continue
     columns=[v0,v1,v2,v3]
     Ms.append([IX[tuple(sum(a*x[r] for a,x in zip(u,columns))%3 for r in range(4))] for u in V])
assert len(Ms)==288
print('number of linear similitudes',len(Ms),flush=True)
assert len({tuple(M) for M in Ms})==len(Ms)

def rank3(M):
 A=[list(row) for row in M]; k=0
 for j in range(len(A[0])):
  i=next((l for l in range(k,len(A)) if A[l][j]),None)
  if i is None:continue
  A[k],A[i]=A[i],A[k]
  A[k]=[x*A[k][j]%3 for x in A[k]]
  for l in range(k+1,len(A)):
   f=A[l][j]
   if f:A[l]=[(x-f*y)%3 for x,y in zip(A[l],A[k])]
  k+=1
 return k
assert rank3([[u[i]*u[j]%3 for i in range(4) for j in range(i,4)] for u in J])==9
for A in Ms:
 assert len(set(A))==81 and {norm(V[A[IX[d]]]) for d in J}==set(J)
assert (81-1)*(81-3)*(81-9)*(81-27)//len(Ms)==84240
print('PG(3,3) J9 normal form must cover all 84240.',flush=True)

def orbits(SS):
 SS=set(SS);out=[]
 while SS:
  L=min(SS);Ls={can_rep([M[j] for j in L]) for M in Ms}
  assert Ls<=SS
  SS-=Ls
  out.append((L,len(Ls)))
 return out
comp_orb=orbits(complete)
assert [n for A,n in comp_orb]==[72,144,18,72,36,12]
print('complete J-flag orbit reps',comp_orb,flush=True)

def affind(P,k,L,emit,stop=False):
 if k==0:
  emit(L)
  return stop
 if P.bit_count()<k:return False
 ns,cs=color(P)
 for z,c in zip(reversed(ns),reversed(cs)):
  if c<k:return False
  b=1<<z;P^=b
  bad=0
  for a in L:bad|=THIRD[z][a]
  if affind(P&E[z]&~bad,k-1,L+[z],emit,stop):return True
 return False
def compare(A,B):
 hs=[FULL,FULL]
 for a in A:
  for b in B:
   hs[0]&=~(1<<ADD[a][b])
   hs[1]&=~(1<<SUB[a][b])
 return hs

OO=orbits(sol)
assert len(OO)==34 and sum(m for A,m in OO)==3682 and sum(cp(A) for A,_ in OO)==6
print("all pointed K19 orbits",len(OO),"complete",sum(cp(A) for A,_ in OO),flush=True)

B9=set()
affind(E[0],8,[0],lambda U:B9.add(can_rep(U)))
assert len(B9)==19968

V4=tuple(product(range(3),repeat=4))
P5=[v for v in product(range(3),repeat=5) if next((x for x in v if x),0)==1]
V5=list(product(range(3),repeat=5));S4=V
V=V5
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def scale(m,x):return tuple(m*c%3 for c in x)
V=S4
OO9=orbits(B9)
assert len(OO9)==120 and sum(m for A,m in OO9)==19968
allK=[tuple(sorted({norm(x+(0,)) for x in J}|{norm(V[a]+(1,)) for a in A})) for A,m in OO9]
def combine(V,L):
 return tuple(sum(v[i]*c for v,c in zip(V,L))%3 for i in range(5))
REPS=[0,1,2,3,5,7,8,9,11,12,13,14,16,17,18,20,22,23,24,25,26,27,30,31,32,33,35,36,37,38,40,41,43,44,46,47,50,51,56,57,63,64,66,67,68,69,70,72,74,76,77,78,79,80,81,82,83,84,85,86,87,88,89,91,92,95,102,103,104,105,106,107,113,118]
MAPS=[
(4,3,((0, 1, 2, 1, 1), (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 1, 0, 2, 0), (1, 1, 1, 1, 0))),
(6,5,((0, 1, 2, 1, 1), (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 1, 0, 2, 0), (1, 1, 1, 1, 0))),
(10,3,((1, 0, 1, 1, 2), (1, 0, 2, 0, 1), (0, 0, 2, 0, 0), (0, 1, 0, 2, 0), (0, 2, 0, 1, 2))),
(15,12,((1, 2, 2, 2, 1), (0, 1, 0, 2, 1), (0, 0, 0, 1, 0), (2, 0, 1, 0, 0), (2, 2, 2, 1, 0))),
(19,9,((1, 2, 2, 2, 1), (1, 2, 0, 1, 0), (1, 2, 2, 0, 1), (0, 0, 1, 0, 0), (2, 2, 1, 2, 0))),
(21,13,((2, 1, 2, 2, 1), (1, 2, 2, 2, 1), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0), (2, 2, 1, 1, 0))),
(28,26,((1, 0, 1, 1, 2), (0, 1, 0, 2, 1), (2, 1, 1, 0, 1), (2, 1, 1, 1, 1), (1, 2, 2, 0, 0))),
(29,14,((1, 0, 0, 2, 1), (0, 1, 0, 2, 1), (0, 0, 0, 2, 0), (1, 1, 2, 2, 1), (0, 0, 0, 0, 2))),
(34,26,((2, 1, 2, 2, 1), (1, 2, 2, 2, 1), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0), (2, 2, 1, 1, 0))),
(39,32,((2, 2, 0, 0, 2), (0, 1, 1, 1, 2), (2, 1, 2, 2, 2), (0, 0, 1, 2, 0), (1, 2, 0, 1, 0))),
(42,37,((2, 1, 2, 2, 1), (1, 2, 2, 2, 1), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0), (2, 2, 1, 1, 0))),
(45,36,((2, 1, 2, 1, 2), (0, 1, 0, 0, 0), (2, 2, 2, 2, 1), (0, 0, 0, 1, 0), (1, 1, 2, 1, 0))),
(48,5,((1, 0, 2, 0, 1), (0, 2, 2, 2, 1), (1, 2, 2, 1, 1), (0, 0, 2, 0, 0), (0, 2, 0, 1, 2))),
(49,5,((2, 0, 2, 1, 2), (2, 1, 0, 1, 0), (2, 1, 0, 2, 2), (0, 2, 2, 1, 0), (1, 2, 2, 0, 0))),
(52,30,((2, 2, 0, 0, 2), (0, 1, 1, 1, 2), (2, 1, 2, 2, 2), (0, 0, 1, 2, 0), (0, 0, 0, 1, 1))),
(53,50,((1, 1, 1, 1, 1), (0, 2, 2, 2, 1), (0, 0, 2, 1, 0), (2, 0, 1, 1, 0), (2, 2, 2, 1, 0))),
(54,35,((1, 0, 1, 2, 1), (2, 2, 1, 1, 0), (1, 2, 0, 2, 1), (2, 1, 2, 1, 0), (2, 1, 0, 2, 0))),
(55,31,((1, 0, 2, 0, 1), (0, 1, 2, 0, 1), (1, 1, 2, 2, 1), (0, 0, 2, 0, 0), (0, 0, 0, 0, 2))),
(58,40,((2, 1, 2, 1, 2), (0, 1, 0, 0, 0), (2, 2, 2, 2, 1), (0, 0, 0, 2, 0), (1, 1, 2, 2, 0))),
(59,41,((2, 1, 2, 1, 2), (0, 1, 0, 0, 0), (2, 2, 2, 2, 1), (0, 0, 0, 1, 0), (1, 1, 2, 1, 0))),
(60,46,((2, 1, 2, 2, 1), (1, 2, 2, 2, 1), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0), (2, 2, 1, 1, 0))),
(61,2,((1, 2, 2, 2, 1), (0, 1, 0, 2, 1), (1, 2, 0, 2, 1), (0, 0, 0, 2, 0), (0, 0, 0, 0, 2))),
(62,32,((2, 1, 1, 1, 2), (0, 0, 2, 2, 2), (2, 1, 2, 2, 2), (0, 0, 1, 2, 0), (0, 1, 2, 0, 1))),
(65,23,((0, 2, 2, 1, 1), (0, 2, 0, 0, 0), (1, 2, 2, 0, 1), (0, 0, 1, 0, 0), (2, 2, 1, 2, 0))),
(71,44,((2, 1, 1, 1, 2), (1, 2, 1, 0, 0), (1, 2, 0, 0, 1), (1, 2, 0, 1, 1), (1, 0, 2, 1, 2))),
(73,72,((1, 1, 2, 2, 2), (2, 1, 1, 0, 0), (1, 0, 1, 1, 0), (1, 1, 1, 0, 2), (0, 0, 1, 1, 1))),
(75,64,((0, 2, 2, 0, 1), (1, 2, 0, 1, 0), (0, 0, 2, 0, 0), (1, 1, 1, 1, 2), (0, 0, 1, 1, 1))),
(90,13,((1, 0, 2, 1, 1), (0, 2, 0, 1, 2), (1, 1, 2, 2, 1), (0, 2, 0, 0, 2), (0, 0, 2, 2, 2))),
(93,92,((2, 1, 2, 2, 1), (2, 2, 0, 0, 2), (0, 0, 1, 2, 0), (0, 1, 1, 1, 0), (0, 0, 0, 1, 1))),
(94,26,((2, 0, 2, 1, 2), (0, 1, 2, 0, 1), (2, 2, 1, 1, 2), (0, 1, 0, 0, 1), (0, 0, 1, 1, 1))),
(96,91,((2, 1, 2, 2, 1), (2, 2, 0, 0, 2), (0, 0, 1, 2, 0), (0, 1, 1, 1, 0), (0, 0, 0, 1, 1))),
(97,91,((2, 2, 2, 2, 2), (2, 1, 0, 1, 0), (0, 2, 1, 1, 0), (0, 0, 1, 2, 1), (0, 1, 0, 2, 1))),
(98,92,((2, 0, 2, 1, 2), (2, 1, 0, 2, 0), (2, 1, 0, 0, 2), (0, 2, 2, 2, 0), (1, 2, 2, 0, 0))),
(99,7,((1, 0, 2, 1, 1), (2, 2, 2, 1, 0), (1, 2, 2, 0, 1), (2, 1, 2, 2, 0), (2, 1, 1, 0, 0))),
(100,87,((1, 1, 1, 0, 1), (2, 1, 0, 2, 0), (1, 2, 2, 0, 1), (2, 1, 2, 2, 0), (2, 1, 1, 0, 0))),
(101,85,((2, 1, 1, 0, 1), (0, 1, 1, 0, 2), (1, 1, 0, 2, 2), (0, 1, 2, 2, 2), (2, 2, 2, 1, 0))),
(108,86,((1, 2, 2, 0, 2), (0, 1, 1, 0, 2), (1, 0, 1, 0, 0), (1, 2, 2, 1, 1), (1, 1, 2, 1, 0))),
(109,107,((0, 0, 2, 2, 2), (2, 1, 1, 1, 2), (0, 0, 2, 1, 0), (1, 2, 1, 1, 1), (2, 2, 2, 1, 0))),
(110,86,((2, 0, 0, 2, 1), (0, 0, 1, 0, 1), (2, 1, 2, 2, 0), (0, 1, 1, 0, 0), (2, 1, 0, 1, 0))),
(111,84,((2, 1, 1, 0, 1), (0, 1, 1, 0, 2), (0, 1, 2, 2, 2), (2, 2, 0, 1, 1), (0, 2, 1, 2, 2))),
(112,89,((1, 0, 1, 2, 1), (0, 0, 0, 0, 1), (1, 0, 1, 0, 1), (0, 1, 1, 0, 0), (0, 2, 1, 0, 2))),
(114,113,((1, 0, 1, 1, 2), (0, 0, 0, 0, 1), (2, 2, 0, 1, 1), (2, 1, 0, 0, 1), (1, 2, 0, 1, 0))),
(115,33,((1, 0, 1, 2, 1), (2, 2, 1, 1, 0), (1, 2, 1, 2, 0), (2, 1, 0, 1, 2), (1, 2, 0, 1, 0))),
(116,81,((1, 2, 1, 2, 0), (0, 0, 1, 2, 1), (1, 1, 2, 0, 0), (1, 2, 2, 0, 1), (2, 1, 1, 0, 0))),
(117,66,((2, 0, 1, 2, 2), (1, 1, 2, 2, 0), (2, 1, 1, 2, 0), (1, 2, 2, 0, 1), (2, 1, 2, 0, 0))),
(119,47,((2, 2, 2, 0, 0), (0, 0, 1, 1, 1), (1, 2, 1, 2, 0), (2, 2, 1, 2, 1), (2, 1, 0, 1, 0)))
]
base=0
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
