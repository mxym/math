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

CPP="#include <bits/stdc++.h>\nusing namespace std;\nusing U=__uint128_t;\ninline int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}\ninline int tz(U x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}\ninline U bt(int u){return U(1)<<u;}\ninline U wide(const uint64_t* p){return (U(p[1])<<64)|p[0];}\nconst U FULL=(U(1)<<81)-1;\nU E[81],TH[81][81],ban[81],CM[120];\nvector<array<uint64_t,4>> rows;\nU CC;\nbool collect;\nint Q[120],ADD[81][81],NEG[81],Csel[12],Dsel[12],NN,mind;\nint color(U p,int *I,int *R){int k=0,n=0;while(p){k++;U q=p;while(q){int j=tz(q);p^=bt(j);q&=~(bt(j)|E[j]);I[n]=j;R[n++]=k;}}return n;}\nbool place(U &p,U s,int i){\n for(int j=0;j<NN;j++)if(CM[j]&bt(i)){\n   int v=pc(s&CM[j]);\n   if(v>Q[j])return false;\n   if(v==Q[j])p&=~CM[j];\n }\n return true;\n}\nbool dtry(U p,int k,int l,U s){\n if(!k){if(!collect)return true;rows.push_back({uint64_t(CC),uint64_t(CC>>64),uint64_t(s),uint64_t(s>>64)});return false;}\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i];\n  for(int j=0;j<l;j++)q&=~TH[i][Dsel[j]];\n  U ns=s|bt(i);\n  if(!place(q,ns,i))continue;\n  Dsel[l]=i;\n  if(dtry(q,k-1,l+1,ns))return true;\n }\n return false;\n}\nbool ctry(U p,U d,int k,int l,U s){\n if(pc(p)<k||pc(d)<mind)return false;\n if(!k){CC=s;return dtry(d,mind,0,0);}\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i],t=d&~ban[i];\n  if(pc(t)<mind)continue;\n  for(int j=0;j<l;j++)q&=~TH[i][Csel[j]];\n  U ns=s|bt(i);\n  if(!place(q,ns,i))continue;\n  Csel[l]=i;\n  if(ctry(q,t,k-1,l+1,ns))return true;\n }\n return false;\n}\nextern \"C\" void prep(const int *a,const int *z,const uint64_t *e,int n,const uint64_t *m,const int *q){\n NN=n;\n for(int i=0;i<n;i++){CM[i]=wide(m+2*i);Q[i]=q[i];}\n for(int i=0;i<81;i++)NEG[i]=z[i];\n for(int i=0;i<81;i++){\n  E[i]=wide(e+2*i);\n  for(int j=0;j<81;j++){\n   ADD[i][j]=a[i*81+j];\n   TH[i][j]=bt(NEG[ADD[i][j]]);\n  }\n }\n}\nbool check(const int*a,const int*b,int na,int nc,int nd,int nb){\n mind=nd;\n U p=FULL,d=FULL;\n for(int i=0;i<na;i++)for(int j=0;j<nb;j++){p&=~bt(ADD[a[i]][b[j]]);d&=~bt(ADD[a[i]][NEG[b[j]]]);}\n if(pc(p)<nc||pc(d)<mind)return false;\n for(int c=0;c<81;c++){\n  U s=0;\n  for(int i=0;i<na;i++)s|=bt(NEG[ADD[a[i]][c]]);\n  for(int j=0;j<nb;j++)s|=bt(ADD[b[j]][c]);\n  ban[c]=s;\n }\n return ctry(p,d,nc,0,0);\n}\n\nextern \"C\" bool test(const int*a,const int*b,int na,int nc,int nd,int nb){collect=false;return check(a,b,na,nc,nd,nb);}\nextern \"C\" uint64_t opts(const int*a,const int*b,int na,int nc,int nd,int nb){rows.clear();collect=true;check(a,b,na,nc,nd,nb);collect=false;return rows.size();}\nextern \"C\" const uint64_t *arr(){return rows.empty()?nullptr:rows[0].data();}\n"
import os, sys, subprocess, ctypes
from pathlib import Path
from tempfile import TemporaryDirectory
assert __debug__, "Do not run with -O."
assert set(sys.argv[1:]) <= {"--memfd"}
if "--memfd" in sys.argv:
  # Optional Linux/GNU mode: keep build objects in ephemeral memory, not the filesystem.
  fd0=os.memfd_create('cap-object');fd1=os.memfd_create('cap-library')
  so0=f'/proc/self/fd/{fd0}';so1=f'/proc/self/fd/{fd1}'
  def gccfile(name):
    return subprocess.check_output(['g++','-print-file-name='+name],text=True).strip()
  subprocess.run(['g++','-pipe','-fPIC','-std=c++17','-mpopcnt','-O3','-x','c++','-c','-','-o',so0],input=CPP.encode(),pass_fds=(fd0,fd1),check=True)
  subprocess.run(['ld','-shared',gccfile('crtbeginS.o'),so0,gccfile('libstdc++.so'),gccfile('crtendS.o'),'-o',so1],pass_fds=(fd0,fd1),check=True)
  lib=ctypes.CDLL(so1)
else:
  with TemporaryDirectory(prefix='pg63-h46-') as tmp:
    src=Path(tmp)/'h46.cpp'; bin=Path(tmp)/'h46.so'
    src.write_text(CPP)
    subprocess.run(['g++','-std=c++17','-pipe','-O3','-shared','-fPIC',str(src),'-o',str(bin)],check=True)
    lib=ctypes.CDLL(str(bin))
def ia(values):
 d=tuple(values);return (ctypes.c_int*len(d))(*d)
def ua(values):
 d=tuple(values);return (ctypes.c_uint64*len(d))(*d)
u64=(1<<64)-1

def pk(v,k):return [(v>>(64*j))&u64 for j in range(k)]

from functools import lru_cache
old=((1,0),(0,1),(1,1),(2,1))
def charts():
 for switch in (0,1):
  for a,b in product((1,2),repeat=2):
   u=scale(a,old[switch]);v=scale(b,old[1-switch])
   coords={plus(scale(s,u),v,t):(s,t) for s,t in product(range(3),repeat=2)}
   out={}
   for j,h in enumerate(old):
    s,t=coords[h]
    inv=t if t else s
    ind=old.index(scale(inv,(s,t)))
    out[ind]=(j,inv)
   assert set(out[0][:1])|set(out[1][:1])=={0,1}
   yield tuple(out[i] for i in range(4))
perm=list(charts()); assert len(set(perm))==8
@lru_cache(maxsize=None)
def trans(A):
 sets=[]
 for j,G in enumerate(Ms):
  R=[G[x] for x in A]
  B,shift=min((tuple(sorted(ADD[NEG[y]][x] for x in R)),NEG[y]) for y in R)
  sets.append((B,shift))
 return tuple(sets)
@lru_cache(maxsize=None)
def lead(A):
 X=trans(A)
 a=min(B for B,q in X)
 return a,tuple((j,q) for j,(B,q) in enumerate(X) if B==a)
def representative(A,S):
 bb=[list(A),[],[],[]]
 for v in S:bb[1+v%3].append(v//3)
 assert tuple(map(len,bb))==(10,10,9,9)
 opts=[]
 for d in perm:
  u=[tuple(sorted(bb[j] if t==1 else [NEG[v] for v in bb[j]])) for j,t in d]
  a,ls=lead(u[0])
  opts.append((a,ls,u))
 am=min(a for a,l,u in opts)
 cand=[]
 for a,ls,u in opts:
  if a!=am:continue
  TB=trans(u[1])
  for j,p in ls:
   b,q=TB[j];G=Ms[j]
   C=tuple(sorted(ADD[ADD[p][q]][G[x]] for x in u[2]))
   D=tuple(sorted(ADD[ADD[NEG[p]][q]][G[x]] for x in u[3]))
   cand.append((a,b,C,D))
 return min(cand)
EXP={2:2,4:2,5:2,19:512,20:512,21:22,23:2,24:512,26:30,27:30,33:22}
QQ=set()
for j,(A,w) in enumerate(OO):
 if j not in EXP:continue
 F,T=tails(A)
 assert len(F)==EXP[j] and T.get('D8 cap',0)==0
 for W in F:QQ.add(representative(A,W))
 print('9-cell H47 normalization',j,len(F),'unique whole H47/J9 profiles',len(QQ),flush=True)
assert len(QQ)==155
print('9-cell total physical H47/J9 profiles',len(QQ),flush=True)
def valid(L):
 W=sum(1<<x for x in L)
 return all((W&u).bit_count()<=q for u,q in sens)
sens=[]
for v in V4:
 q=9-sum(sum(x*y for x,y in zip(v,a))%3==0 for a in J)
 T=[0,0,0]
 for i,a in enumerate(V):T[sum(x*y for x,y in zip(v,a))%3]|=1<<i
 sens.extend((t,q) for t in T)
sens.sort(key=lambda s:s[1])
R=set()
def e(L):
 if valid(L):R.add(can_rep(L))
affind(E[0],8,[0],e)
assert len(R)==17250
print('ambient central 9-bank profiles over J9',len(R),flush=True)
lib.prep(ia(i for row in ADD for i in row),ia(NEG),ua(v for x in E for v in pk(x,2)),len(sens),ua(v for x,q in sens for v in pk(x,2)),ia(q for x,q in sens))

lib.test.restype=ctypes.c_bool
lib.opts.restype=ctypes.c_uint64
lib.arr.restype=ctypes.POINTER(ctypes.c_uint64)
XY=old
TH=THIRD
add=plus
Pos=[scale(sign,z) for z in XY for sign in (1,2)]
assert len(set(Pos))==8
XIB={z:i for i,z in enumerate(Pos)}
dline={};trilines={}
for i in range(8):
 for j in range(i):
  z=add(Pos[j],Pos[i],-1)
  eta=z[1] or z[0]
  dline[i,j]=(XY.index(scale(eta,z)),eta)
  z=scale(2,add(Pos[j],Pos[i]))
  if any(z):trilines[i,j]=XIB[z]
@lru_cache(maxsize=40000)
def forbid(row,dx,sign):
 a=0
 for i in bits(row):
  for j in BB[dx]:
   a|=1<<(ADD[i][j] if sign==1 else SUB[i][j])
 return a
@lru_cache(maxsize=300000)
def forbid3(a,b):
 q=0
 for i in bits(a):
  for j in bits(b):q|=TH[i][j]
 return q
def coupled(opts):
 prior=[None]*8;order=sorted(range(4),key=lambda i:len(opts[i]));stats=Counter()
 def rec(k):
  stats['nodes']+=1
  if k==4:return tuple(prior)
  h=order[k]
  for a,b in opts[h]:
   ww=(a,b);ok=True
   for d,v in enumerate(ww):
    i=2*h+d
    for j,w in enumerate(prior):
     if w is None:continue
     if i>j:d0,s=dline[i,j]
     else:d0,s=dline[j,i];s=3-s
     if w&forbid(v,d0,s):ok=False;break
     t=trilines.get((max(i,j),min(i,j)))
     if t is not None and prior[t] is not None and prior[t]&forbid3(min(v,w),max(v,w)):
      ok=False;break
    if not ok:break
   if not ok:continue
   prior[2*h],prior[2*h+1]=ww
   ans=rec(k+1)
   if ans:return ans
   prior[2*h],prior[2*h+1]=(None,None)
  return None
 return rec(0),stats


known={int(h):[tuple(v) for v in A] for h,A in {"136":[[0,1,11,21,22,30,31,53,74],[0,1,14,21,22,32,62,72,73]],"137":[[0,1,11,21,22,30,31,53,74],[0,1,14,21,22,32,62,72,73]],"138":[[0,1,11,21,22,30,31,53,74],[0,1,14,21,22,32,62,72,73]],"139":[[0,1,11,21,22,30,31,53,74],[0,1,14,21,22,32,62,72,73]],"140":[[0,1,11,21,22,30,31,53,74],[0,1,14,21,22,32,62,72,73]],"151":[[0,1,5,12,13,29,57,58,68],[0,1,8,24,25,33,34,53,56]],"152":[[0,1,5,8,12,16,38,58,60],[0,1,5,8,21,25,31,33,74]],"153":[[0,1,5,12,13,29,57,58,68],[0,1,8,24,25,33,34,53,56]],"154":[[0,1,3,4,15,16,29,32,71],[0,1,3,4,24,25,53,56,59]]}.items()}
KnownShape={h:tuple(tuple(v) for v in B) for h,B in [[136,[[0,1,3,4,11,23,30,31,54,55],[0,1,3,4,17,35,56,59,60,61],[10,28,39,41,45,47,70,75,77],[15,33,37,38,52,53,66,73,74]]],[137,[[0,1,3,4,11,23,30,31,54,55],[0,1,3,4,17,35,56,59,60,71],[10,28,39,41,45,47,70,75,77],[15,33,37,38,52,53,66,73,74]]],[138,[[0,1,3,4,11,23,30,31,54,55],[0,1,3,4,17,35,56,60,61,71],[10,28,39,41,45,47,70,75,77],[15,33,37,38,52,53,66,73,74]]],[139,[[0,1,3,4,11,23,30,31,54,55],[0,1,3,4,17,35,59,60,61,71],[10,28,39,41,45,47,70,75,77],[15,33,37,38,52,53,66,73,74]]],[140,[[0,1,3,4,11,23,30,31,54,55],[0,1,3,4,29,32,33,34,53,62],[25,39,41,46,61,69,71,75,77],[21,37,38,51,57,67,68,73,74]]],[151,[[0,1,3,4,17,35,56,59,60,61],[0,1,11,14,21,22,38,50,56,68],[6,8,16,30,32,34,42,44,58],[15,25,26,45,70,71,73,74,78]]],[152,[[0,1,3,4,17,35,56,59,60,61],[0,4,10,12,26,35,37,39,45,49],[2,6,28,30,32,34,36,44,67],[13,17,19,20,21,24,50,52,63]]],[153,[[0,1,3,4,17,35,56,59,60,71],[0,1,11,14,21,22,38,50,56,68],[6,8,16,30,32,34,42,44,58],[15,25,26,45,70,71,73,74,78]]],[154,[[0,1,3,4,17,35,56,59,60,71],[0,1,11,23,26,29,36,37,50,53],[10,13,52,63,65,66,68,78,80],[21,27,33,55,56,61,62,76,77]]]]}
assert set(known)==set(KnownShape) and sum(map(len,known.values()))==18
checked=0

for h,bb in enumerate(sorted(QQ)):
 if h in known: assert bb==KnownShape[h]
 BB=bb;passcounts=[0]*4;sur=[];loc=Counter()
 for A in sorted(R):
  L=[];p=ia(A)
  for i,B in enumerate(bb):
   X=FULL;Y=FULL
   for a in A:
    for b in B:
     X&=~(1<<ADD[a][b]);Y&=~(1<<SUB[a][b])
   L.append((min(X.bit_count(),Y.bit_count()),i))
  for k,(_,i) in enumerate(sorted(L)):
   B=bb[i];passcounts[k]+=1
   if not lib.test(p,ia(B),len(A),9,9,len(B)):break
  else:
   assert A in known.get(h,[])
   checked+=1
   sur.append(A);opts=[]
   for i,B in enumerate(bb):
    q=lib.opts(p,ia(B),len(A),9,9,len(B));assert q
    T=lib.arr();opts.append([(T[j]+(T[j+1]<<64),T[j+2]+(T[j+3]<<64)) for j in range(0,4*q,4)])
   ans,stats=coupled(opts);loc.update(stats)
   print('N128 J9 9-cell physical coupler',h,A,tuple(map(len,opts)),ans,stats,flush=True)
   assert ans is None
 assert sorted(sur)==sorted(known.get(h,[]))
 print('N128 J9 one-H47 coupled 9-cell',h,passcounts,len(sur),loc,flush=True)
 if sur:forbid.cache_clear();forbid3.cache_clear()

assert checked==18
print('N128 one-H47 / J9: 155 physical shapes, 17250 centers each, 18 full coupled exclusions',flush=True)
