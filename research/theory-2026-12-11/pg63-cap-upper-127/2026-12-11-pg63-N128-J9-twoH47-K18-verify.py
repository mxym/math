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
def plus(a,b,s=1):return tuple((x+s*y)%3 for x,y in zip(a,b))
def neg(a):return tuple(-x%3 for x in a)
def pro(a):return next(x for x in a if x)==1
def norm(a):return a if pro(a) else neg(a)
J=[a for a in V if any(a) and pro(a) and (a[0]*a[1]+a[2]*a[2]+a[3]*a[3])%3==0 and a!=(1,0,0,0)]
assert len(J)==9
ADD=[[IX[plus(a,b)] for b in V] for a in V]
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
  for s in (1,2):Jblock.add(norm(plus(a,b,s)))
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
def tails(A):
 F=set();ct=Counter()
 for B in sorted(sol):
  hc,hd=compare(A,B)
  dban=[sum(1<<p for p in {NEG[ADD[a][u]] for a in A}|{ADD[b][u] for b in B}) for u in range(N)]
  for sz,tz in [(10,8),(9,9)]:
   def together(P,D,k,C):
    ct['nodes']+=1
    if D.bit_count()<tz:return
    if not k:
     ct['D'+str(tz)+' hole']+=1
     def found(L):
      ct['D'+str(tz)+' cap']+=1
      F.add(tuple(sorted([3*x for x in B]+[3*x+1 for x in C]+[3*NEG[x]+2 for x in L])))
     affind(D,tz,[],found)
     return
    if P.bit_count()<k:return
    ns,cs=color(P)
    for z,c in zip(reversed(ns),reversed(cs)):
     if c<k:return
     P^=1<<z
     db=D&~dban[z]
     if db.bit_count()<tz:continue
     bad=0
     for a in C:bad|=THIRD[z][a]
     together(P&E[z]&~bad,db,k-1,C+[z])
   together(hc,hd,sz,[])
 return sorted(F),ct
def paired(F,A):
 K={norm(a+(0,)) for a in J}|{norm(V[a]+(1,)) for a in A}
 V5=list(product(range(3),repeat=5));I5={v:i for i,v in enumerate(V5)};FF=(1<<243)-1
 decode=lambda r:V[r//3]+(r%3,)
 D=[tuple(I5[decode(a)] for a in L) for L in F]
 G=[[I5[plus(a,b)] for b in V5] for a in V5]
 H=[[I5[plus(a,b,-1)] for b in V5] for a in V5]
 pref=Counter();su=[];d0={}
 def capok(mask,k0):
  if (mask,k0) in d0:return d0[mask,k0]
  U=[V5[i] for i in bits(mask)]
  I={a:j for j,a in enumerate(U)}
  Ea=[0]*len(U);Ta=[[0]*len(U) for _ in U]
  for j,a in enumerate(U):
   for i,b in enumerate(U[:j]):
    if norm(plus(a,b,-1)) not in K:Ea[j]|=1<<i;Ea[i]|=1<<j
    c=neg(plus(a,b))
    if c in I:Ta[i][j]=Ta[j][i]=1<<I[c]
  def color(P):
   no=[];cols=[];k=0
   while P:
    k+=1;Q=P
    while Q:
     b=Q&-Q;j=b.bit_length()-1;P^=b;Q&=~(b|Ea[j])
     no.append(j);cols.append(k)
   return no,cols
  def dfs(P,S,k):
   if k==0:return True
   if P.bit_count()<k:return False
   no,cols=color(P)
   for j,c in zip(reversed(no),reversed(cols)):
    if c<k:return False
    P^=1<<j;x=0
    for i in S:x|=Ta[j][i]
    if dfs(P&Ea[j]&~x,S+[j],k-1):return True
   return False
  ans=dfs((1<<len(U))-1,[],k0)
  d0[mask,k0]=ans
  return ans
 for i,A0 in enumerate(D):
  for j,B0 in enumerate(D[:i+1]):
   P0=FF^sum(1<<x for x in {G[a][b] for a in A0 for b in B0})
   P1=FF^sum(1<<x for x in {H[a][b] for a in A0 for b in B0})
   p0,p1=P0.bit_count(),P1.bit_count();raw=tuple(sorted((p0,p1)))
   if min(raw)<23 or sum(raw)<52:continue
   pref[raw]+=1
   if any(capok(P0,x) and capok(P1,52-x) for x in range(23,30)):su.append((i,j,p0,p1))
 return pref,d0,su

from functools import lru_cache
from itertools import product
from collections import defaultdict
F5=list(product(range(3),repeat=5))
J5={x:i for i,x in enumerate(F5)}
AD5=[[J5[plus(x,y)] for y in F5] for x in F5]
NE5=[J5[neg(x)] for x in F5]
@lru_cache(maxsize=None)
def canon(Q):
  best=None;keep=[]
  for j,M0 in enumerate(Ms):
   Z=tuple(M0[x] for x in Q)
   for v in Z:
    w=tuple(sorted(ADD[NEG[v]][x] for x in Z))
    if best is None or w<best:best=w;keep=[]
    if w==best:keep.append((j,NEG[v]))
  return best,tuple(keep)
def cf(B):
 return min(tuple(sorted(AD5[NE5[y]][x] for x in P)) for P in (B,tuple(NE5[x] for x in B)) for y in P)
def remap(A,F0,iq):
 old=((1,0),(0,1),(1,1),(2,1));u=old[iq];v=(0,1)
 def char(a):
  for s,t in product(range(3),repeat=2):
   if plus(scale(s,u),v,t)==a:return s,t
 maps=[char(a) for a in old]
 assert maps[iq]==(1,0)
 G0=[[] for _ in range(4)]
 G0[0]=list(A)
 for b in F0:G0[1+b%3].append(b//3)
 assert tuple(map(len,G0))==(10,10,9,9)
 K0=tuple(sorted(G0[iq]))
 seen=set();R,T=canon(K0)
 for j,q in T:
  M=Ms[j];W=[]
  for k,L in enumerate(G0):
   if k==iq:continue
   s,t=maps[k];d=NEG[q] if s==2 else q if s==1 else 0
   for w in L:
    x=ADD[M[w]][d]; Y=V[x]+(s,)
    W.append(J5[scale(t,Y)])
  seen.add(cf(tuple(W)))
 return R,seen
CC=defaultdict(set);tos=0
EXP={2:2,4:2,5:2,19:512,20:512,21:22,23:2,24:512,26:30,27:30,33:22}
for i,(A,w) in enumerate(OO):
 if i not in EXP:continue
 F,T=tails(A)
 assert len(F)==EXP[i] and T.get('D8 cap',0)==0
 tos+=len(F)
 for W in F:
  for iq in (2,3):
   R,L=remap(A,W,iq);CC[R]|=L
 print('N128 K18 pivot input orbit',i,len(F),'total types',len(CC),'tails',sum(map(len,CC.values())),flush=True)
assert tos==1648
assert sorted(map(len,CC.values()))==[11,18,18,22,128,128,128]
print('K18 charts',len(CC),sorted(Counter(map(len,CC.values())).items()),flush=True)
for i,(R,C) in enumerate(sorted(CC.items())):
 R0=sorted(tuple(3*(x//3)+(x%3) for x in W) for W in C)
 P,G,S=paired(R0,R)
 assert not S
 print('N128 K18 pair',i,len(C),len(G),sum(P.values()),'remaining',len(S),S[:4],flush=True)
