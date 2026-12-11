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
def admiss(ty,omit):
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A,U=model(p);j=next(i for i,v in enumerate(p) if v)
 drop=lambda a:a[:j]+a[j+1:]
 charts={drop(scale(dot(p,a),a)):a for a in Hill if dot(p,a)}
 af=[charts[a] for a in A]
 N=[q for q in P6 if sum(dot(q,x)==0 for x in Hill)==20]
 omit_original=next(x for x in Hill if not dot(x,p) and norm(drop(x))==X[omit])
 req={sum(1<<i for i,x in enumerate(af) if not dot(x,q)) for q in N if dot(omit_original,q)}
 # Drop supersets of already-required masks. Geometry makes distinction only count, not needed for ext result.
 live=[]
 for a in sorted(req,key=lambda v:(v.bit_count(),v)):
  if not any(a&b==b for b in live):live.append(a)
 assert all(live)
 full=(1<<36)-1
 S=[];calls=0
 def search(cur,free,b,need):
  nonlocal calls
  calls+=1
  if not need:
   assert all(cur&t for t in req)
   U=list(bits(free))
   for V0 in combinations(U,b):S.append(cur|sum(1<<v for v in V0))
   return
  if not b:return
  # Greedily pack disjoint necessary sets as a lower bound on needed points.
  todo=sorted((a&free for a in need),key=int.bit_count)
  if not todo[0]:return
  W=0;j=0
  for a in todo:
   if not W&a:
    W|=a;j+=1
  if j>b:return
  U0=todo[0]
  while U0:
   k=U0&-U0;U0^=k;free^=k
   search(cur|k,free,b-1,[a for a in need if not a&k])
 search(0,full,7,live)
 assert len(set(S))==len(S)
 print('N132 48no20',ty,omit,'clauses',len(req),len(live),'sizes',Counter(x.bit_count() for x in live),'calls',calls,'solutions',len(S),'sample',S[:8],flush=True)
 return X,A,S


from itertools import permutations
def make_cut_maps(ty,p,X,A):
 from itertools import product
 k=next(i for i,x in enumerate(p) if x);IX={x:i for i,x in enumerate(X)};M=set()
 ins=lambda y:y[:k]+((-dot(p[:k]+p[k+1:],y))%3,)+y[k:]
 xp=[ins(y) for y in X]
 for per in permutations(range(6)):
  L=tuple(i for i,j in enumerate(per) if p[j])
  if L!=tuple(i for i,j in enumerate(p) if j):continue
  def perm(u):return tuple(u[j] for j in per)
  if any(supp(perm(u)) not in T for u in Hill if not all(u)):continue
  for sg in product((1,2),repeat=6):
   if sg.count(2)%2 or len({sg[i] for i in L})!=1:continue
   y=[tuple(t*a%3 for t,a in zip(sg,perm(u))) for u in xp]
   M.add(tuple(IX[norm(u[:k]+u[k+1:])] for u in y))
 return M
def orbits(maps,r,n):
 C=set()
 for R in combinations(range(n),r):
  if R in C:continue
  Q={tuple(sorted(p[i] for i in R)) for p in maps}
  assert Q and R in Q and not(Q&C)
  C.update(Q)
  yield R,len(Q)
 assert len(C)==comb(n,r)

def evalrow(u):
 return tuple(u[i]*u[j]%3 for i in range(6) for j in range(i,6))
def reduce3(A,D=21):
 rows=[list(a) for a in A]; piv=[];k=0
 for t in range(D):
  j=next((j for j in range(k,len(rows)) if rows[j][t]),None)
  if j is None:continue
  rows[j],rows[k]=rows[k],rows[j]
  rows[k]=[r*rows[k][t]%3 for r in rows[k]];piv.append(t)
  for j in range(k+1,len(rows)):
   z=rows[j][t]
   if z: rows[j]=[(x-z*y)%3 for x,y in zip(rows[j],rows[k])]
  k+=1
 return k,any(any(a[D:]) for a in rows[k:])


def solve3(A,N=21):
 rows=[list(a) for a in A]; piv=[];k=0
 for t in range(N):
  j=next((j for j in range(k,len(rows)) if rows[j][t]),None)
  if j is None:continue
  rows[j],rows[k]=rows[k],rows[j]
  rows[k]=[r*rows[k][t]%3 for r in rows[k]];piv.append(t)
  for j in range(len(rows)):
   if j==k:continue
   z=rows[j][t]
   if z:rows[j]=[(x-z*y)%3 for x,y in zip(rows[j],rows[k])]
  k+=1
 if any(rows[j][N] for j in range(k,len(rows))):return []
 inds=[i for i in range(N) if i not in piv];L=[]
 for T in product(range(3),repeat=len(inds)):
  w=[0]*N
  for i,c in zip(inds,T):w[i]=c
  for j,t in enumerate(piv):w[t]=(rows[j][N]-sum(rows[j][i]*x for i,x in zip(inds,T)))%3
  L.append(w)
 return L



from itertools import combinations_with_replacement
def warm():
 X,A,S0=admiss("D",0)
 assert len(S0)==12
 for m,R in enumerate(S0):
  S=[a+(0,) for a in X[1:]]+[a+(1,) for i,a in enumerate(A) if not R>>i&1]
  sh=[u for u in P6 if sum(dot(u,a)==0 for a in S)==19]
  Q,=solve3([evalrow(u)+(0,) for u in sh]);M=[[0]*6 for i in range(6)]
  for q,(i,j) in zip(Q,combinations_with_replacement(range(6),2)):
   a=(sum((1 if i==j else 2)*v[i]*v[j] for v in S)-q)%3
   M[i][j]=M[j][i]=a*(1 if i==j else 2)%3
  rad=[u for u in P6 if all(not dot(u,a) for a in M)];assert len(rad)==4
  u,v=rad[:2]
  B=[]
  for a in S6:
   if any(a) and dot(u,a)==dot(v,a)==0 and (not B or rank3(B+[a])>len(B)):B.append(a)
   if len(B)==4:break
  (b0,b1)=[next(a for a in S6 if (dot(u,a),dot(v,a))==z) for z in ((1,0),(0,1))]
  axes=B+[b0,b1];assert rank3(axes)==6
  inv={tuple(sum(a*y[i] for a,y in zip(w,axes))%3 for i in range(6)):w for w in S6}
  J=[];B0=[[] for i in range(4)];XY=[(1,0),(0,1),(1,1),(1,2)]
  for a in S:
   w=inv[a]
   if not any(w[4:]):J.append(norm(w[:4]))
   else:
    z=norm(w[4:]);b=scale(next(x for x in w[4:] if x),w[:4])
    B0[XY.index(z)].append(b)
  assert len(J)==8 and [len(b) for b in B0]==[10]*4
  yield m,set(J),tuple(tuple(sorted(b)) for b in B0)

CPP="#include <bits/stdc++.h>\nusing namespace std;\nusing U=__uint128_t;\ninline int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}\ninline int tz(U x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}\ninline U bt(int u){return U(1)<<u;}\ninline U wide(const uint64_t* p){return (U(p[1])<<64)|p[0];}\nconst U FULL=(U(1)<<81)-1;\nU E[81],TH[81][81],ban[81],CM[120];\nint Q[120],ADD[81][81],NEG[81],Csel[9],Dsel[9],NN;\nint color(U p,int *I,int *R){int k=0,n=0;while(p){k++;U q=p;while(q){int j=tz(q);p^=bt(j);q&=~(bt(j)|E[j]);I[n]=j;R[n++]=k;}}return n;}\nbool place(U &p,U s,int i){\n for(int j=0;j<NN;j++)if(CM[j]&bt(i)){\n   int v=pc(s&CM[j]);\n   if(v>Q[j])return false;\n   if(v==Q[j])p&=~CM[j];\n }\n return true;\n}\nbool dtry(U p,int k,int l,U s){\n if(!k)return true;\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i];\n  for(int j=0;j<l;j++)q&=~TH[i][Dsel[j]];\n  U ns=s|bt(i);\n  if(!place(q,ns,i))continue;\n  Dsel[l]=i;\n  if(dtry(q,k-1,l+1,ns))return true;\n }\n return false;\n}\nbool ctry(U p,U d,int k,int l,U s){\n if(pc(p)<k||pc(d)<9)return false;\n if(!k)return dtry(d,9,0,0);\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i],t=d&~ban[i];\n  if(pc(t)<9)continue;\n  for(int j=0;j<l;j++)q&=~TH[i][Csel[j]];\n  U ns=s|bt(i);\n  if(!place(q,ns,i))continue;\n  Csel[l]=i;\n  if(ctry(q,t,k-1,l+1,ns))return true;\n }\n return false;\n}\nextern \"C\" void prep(const int *a,const int *z,const uint64_t *e,int n,const uint64_t *m,const int *q){\n NN=n;\n for(int i=0;i<n;i++){CM[i]=wide(m+2*i);Q[i]=q[i];}\n for(int i=0;i<81;i++)NEG[i]=z[i];\n for(int i=0;i<81;i++){\n  E[i]=wide(e+2*i);\n  for(int j=0;j<81;j++){\n   ADD[i][j]=a[i*81+j];\n   TH[i][j]=bt(NEG[ADD[i][j]]);\n  }\n }\n}\nextern \"C\" bool test(const int*a,const int*b){\n U p=FULL,d=FULL;\n for(int i=0;i<9;i++)for(int j=0;j<10;j++){p&=~bt(ADD[a[i]][b[j]]);d&=~bt(ADD[a[i]][NEG[b[j]]]);}\n if(pc(p)<9||pc(d)<9)return false;\n for(int c=0;c<81;c++){\n  U s=0;\n  for(int i=0;i<9;i++)s|=bt(NEG[ADD[a[i]][c]]);\n  for(int j=0;j<10;j++)s|=bt(ADD[b[j]][c]);\n  ban[c]=s;\n }\n return ctry(p,d,9,0,0);\n}\n"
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
def test(m,J,BB):
 V4=list(product(range(3),repeat=4));I={v:i for i,v in enumerate(V4)}
 U=(1<<81)-1
 ADD=[[I[add(a,b)] for b in V4] for a in V4]
 NEG=[I[scale(2,a)] for a in V4]
 SUB=[[ADD[i][NEG[j]] for j in range(81)] for i in range(81)]
 TH=[[1<<NEG[ADD[i][j]] for j in range(81)] for i in range(81)]
 E=[U^((1<<i)|sum(1<<ADD[i][I[d]]|1<<ADD[i][I[scale(2,d)]] for d in J)) for i in range(81)]
 BB=[tuple(I[x] for x in B) for B in BB]
 def color(P):
  ns=[];cs=[];k=0
  while P:
   k+=1;W=P
   while W:
    b=W&-W;i=b.bit_length()-1;P^=b;W&=~(b|E[i]);ns.append(i);cs.append(k)
  return ns,cs
 def choose(P,k,L,emit):
  if not k:return emit(L)
  ns,cs=color(P)
  for i,c in zip(reversed(ns),reversed(cs)):
   if c<k:return False
   P^=1<<i;T=0
   for a in L:T|=TH[i][a]
   if choose(P&E[i]&~T,k-1,L+[i],emit):return True
  return False
 normals=projective(V4)
 polar=[]
 for w in normals:
  q=8-sum(dot(w,x)==0 for x in J)
  T=[0]*3
  for i,x in enumerate(V4):T[dot(w,x)]|=1<<i
  polar.extend((u,q) for u in T)
 polar.sort(key=lambda c:c[1])
 assert len(polar)==120
 def valid(L):
  W=sum(1<<x for x in L)
  return all((W&u).bit_count()<=q for u,q in polar)
 lib.prep(ia(i for row in ADD for i in row),ia(NEG),ua(v for x in E for v in pk(x,2)),len(polar),ua(v for x,q in polar for v in pk(x,2)),ia(q for x,q in polar))
 lib.test.restype=ctypes.c_bool
 A0=set()
 def got(L):
  if not valid(L):return
  A0.add(min(tuple(sorted(ADD[NEG[a]][b] for b in L)) for a in L))
 choose(E[0],8,[0],got)
 print('starting 9-center profiles',m,len(A0),flush=True)
 ct=Counter();surv=[]
 for ix,A in enumerate(sorted(A0)):
  if ix%1000==0:print('center progress',m,ix,len(surv),flush=True)
  zs=[]
  P=ia(A)
  for B in BB:
   X=U;Y=U
   for a in A:
    for b in B:
     X&=~(1<<ADD[a][b]);Y&=~(1<<SUB[a][b])
   zs.append((min(X.bit_count(),Y.bit_count()),B))
  ok=True
  for j,(_,B) in enumerate(sorted(zs)):
   ct['test '+str(j)]+=1
   if not lib.test(P,ia(B)):ok=False;break
  if ok:surv.append(A)
 assert not surv
 expect=[14368,868,184,88] if m<=3 else [14368,864,220,56]
 assert [ct['test '+str(j)] for j in range(4)]==expect

 print("N129 H48 radical 9-cells",m,len(A0),[ct['test '+str(j)] for j in range(4)],"survivors",len(surv),"first",surv[:3],flush=True)
for m,J,B in warm():test(m,J,B)
