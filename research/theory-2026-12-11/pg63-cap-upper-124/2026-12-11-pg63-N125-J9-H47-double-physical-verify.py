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
 targets=tuple((a,50-a) for a in range(22,29))
 EE=[sum(1<<j for j,b in enumerate(V5) if a!=b and norm(plus(a,b,-1)) not in K) for a in V5]
 T=[[1<<I5[scale(2,plus(a,b))] for b in V5] for a in V5]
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
 PM=[mk(G,B) for B in D]; QM=[mk(H,B) for B in D]
 for i,A in enumerate(D):
  for j in range(i+1):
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

 return pref,d0,su
import sys
lo,hi=map(int,sys.argv[1:]) if len(sys.argv)>1 else (0,34)
EXP={2:2,4:2,5:2,19:512,20:512,21:22,23:2,24:512,26:30,27:30,33:22}
for j,(A,m) in enumerate(OO[lo:hi],lo):
 if j not in EXP:continue
 F,ct=tails(A)
 assert len(F)==EXP.get(j,0)
 print("N130 J9 H47 tails",j,A,m,cp(A),len(F),ct,flush=True)
 if F:
  P,G,S=paired(F,A)
  assert not S, (j,S[:20])
  print("N126 J9 H47 pairs",j,len(F),"raw",sum(P.values()),"distinct hole graphs",len(G),"survivors",len(S),flush=True)
