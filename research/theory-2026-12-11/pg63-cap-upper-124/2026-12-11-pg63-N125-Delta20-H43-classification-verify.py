#!/usr/bin/env python3
"""Every no9 44-cap with a fixed intact Delta20 lies in a normalized Hill bank.
Python 3.10+ stdlib. Use python FILE 44. Do not use -O.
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

CPP="\n#include <bits/stdc++.h>\nusing namespace std;\nusing U=__uint128_t;\nstruct M{ uint64_t a[4]; M operator|(const M &r)const{return M{{a[0]|r.a[0],a[1]|r.a[1],a[2]|r.a[2],a[3]|r.a[3]}};} bool sub(const M &r)const{return !((a[0]&~r.a[0])|(a[1]&~r.a[1])|(a[2]&~r.a[2])|(a[3]&~r.a[3]));}\n inline int inter(const M &r)const {return __builtin_popcountll(a[0]&r.a[0])+__builtin_popcountll(a[1]&r.a[1])+__builtin_popcountll(a[2]&r.a[2])+__builtin_popcountll(a[3]&r.a[3]);}};\ninline M ct(int i){M t{};t.a[i>>6]=1ULL<<(i&63);return t;}\ninline int pc(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}\ninline U bt(int i){return U(1)<<i;}\ninline int tz(U x){return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}\ninline U wide(const uint64_t*p){return (U(p[1])<<64)|p[0];}\nconst U FULL=(U(1)<<81)-1;\nU E[81],TH[81][81],ban[81];\nint A[12],B[12],ADD[81][81],NEG[81],C[13],D[13],Hidx[500],Hn,Sq[11500],NS,NH,NA;\nM SS[11500],HH[500],W;\nuint64_t nodes,near0,skip0,leafs,skip1;\nint color(U p,int *I,int *R){int k=0,n=0;while(p){k++;U q=p;while(q){int j=tz(q);p^=bt(j);q&=~(bt(j)|E[j]);I[n]=j;R[n++]=k;}}return n;}\nbool dtry(U p,int k,int l,M w,M curr,int *keep,int nr){\n if(!k){\n  leafs++;\n  for(int i=0;i<nr;i++)if(curr.sub(HH[keep[i]])){skip1++;return false;}\n  for(int j=0;j<NS;j++)if(curr.inter(SS[j])>Sq[j])return false;\n  W=curr;return true;\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i];\n  for(int j=0;j<l;j++)q&=~TH[i][D[j]];\n  D[l]=i;\n  if(dtry(q,k-1,l+1,w,curr|ct(3*NEG[i]+2),keep,nr))return true;\n }\n return false;\n}\nbool ctry(U p,U d,int k,int l,int t,M w){\n nodes++;\n if(pc(d)<t)return false;\n if(!k){\n  near0++;int ka[500],nr=0;\n  M w2=w;\n  for(U x=d;x;x&=x-1)w2=w2|ct(3*NEG[tz(x)]+2);\n  for(int j=0;j<Hn;j++)if(w.sub(HH[Hidx[j]])){\n   if(w2.sub(HH[Hidx[j]])){skip0++;return false;}\n   ka[nr++]=Hidx[j];\n  }\n  return dtry(d,t,0,w,w,ka,nr);\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i],zz=d&~ban[i];\n  if(pc(zz)<t)continue;\n  for(int j=0;j<l;j++)q&=~TH[i][C[j]];\n  C[l]=i;\n  if(ctry(q,zz,k-1,l+1,t,w|ct(3*i+1)))return true;\n }\n return false;\n}\nextern \"C\" void prep(const int*a,const int*z,const uint64_t*e,const int*b,int na,int ns,const uint64_t*m,const int*q,int nh,const uint64_t*h){\n NS=ns;NH=nh;NA=na;\n for(int i=0;i<NS;i++){Sq[i]=q[i];for(int j=0;j<4;j++)SS[i].a[j]=m[4*i+j];}\n for(int i=0;i<NH;i++)for(int j=0;j<4;j++)HH[i].a[j]=h[4*i+j];\n for(int i=0;i<NA;i++)A[i]=b[i];\n for(int i=0;i<81;i++)NEG[i]=z[i];\n for(int i=0;i<81;i++){\n  E[i]=wide(e+2*i);\n  for(int j=0;j<81;j++){\n   ADD[i][j]=a[i*81+j];TH[i][j]=bt(NEG[ADD[i][j]]);\n  }\n }\n}\nextern \"C\" bool test(const int*b,int r,uint64_t* out){\n U p=FULL,d=FULL;M w{};\n for(int j=0;j<r;j++){B[j]=b[j];w=w|ct(3*b[j]);}\n Hn=0;\n for(int j=0;j<NH;j++)if(w.sub(HH[j]))Hidx[Hn++]=j;\n for(int i=0;i<NA;i++)for(int j=0;j<r;j++){p&=~bt(ADD[A[i]][B[j]]);d&=~bt(ADD[A[i]][NEG[B[j]]]);}\n for(int c=0;c<81;c++){\n  U s=0;for(int i=0;i<NA;i++)s|=bt(NEG[ADD[A[i]][c]]);\n  for(int j=0;j<r;j++)s|=bt(ADD[B[j]][c]);\n  ban[c]=s;\n }\n nodes=near0=skip0=leafs=skip1=0;\n bool bad=false;\n for(int s=(24-r)/2;s<=min(r,23-r);s++){\n  if(ctry(p,d,s,0,23-r-s,w)){bad=true;break;}\n }\n out[0]=nodes;out[1]=near0;out[2]=skip0;out[3]=leafs;out[4]=skip1;\n if(bad)for(int j=0;j<4;j++)out[5+j]=W.a[j];\n return bad;\n}\n"
import os, sys, subprocess, ctypes
from pathlib import Path
from tempfile import TemporaryDirectory
assert __debug__, "Do not run with -O."
assert sys.argv[1]=="--memfd"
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
 assert max(sum(dot(y,x)==0 for x in K0) for y in Q)==8
 C0={norm(a+(0,)) for a in J}|{norm(V4[a]+(1,)) for a in A}
 assert cap(list(C0)) and len(C0)==20
 p5=projective(list(product(range(3),repeat=5)))
 assert rank3(quadratic_rows(K0))==14
 j0=next(i for i,c in enumerate(p) if c)
 strip0=lambda x:x[:j0]+x[j0+1:]
 inv=lambda x:x[:j0]+((-dot(strip0(p),x))%3,)+x[j0:]
 units=[inv(tuple(int(i==j) for j in range(5))) for i in range(5)]
 assert rank3([[dot(x,y) for y in units] for x in units])==(5 if ty=='D' else 4)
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
 B0={k:set() for k in (8,9,10,11,12)}
 for k in B0:affind(E[0],k-1,[0],lambda L:B0[k].add(can(L)))
 assert [len(B) for B in B0.values()][1:]==[80832,26220,6272,984]
 print(ty,'fixed K20',sorted(C0),'B classes',[len(B) for B in B0.values()],flush=True)

 # Normalize B under the subgroup of the real Hill stabilizer fixing J⊂K.
 from itertools import permutations
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A0,U=model(p);S0=set(X);k=next(i for i,c in enumerate(p) if c)
 strip0=lambda a:a[:k]+a[k+1:]
 join=lambda y:y[:k]+(((-dot(strip0(p),y))%3),)+y[k:]
 z=next(p for p in projective(V) if sum(dot(p,a)==0 for a in X)==8)
 j=next(i for i,c in enumerate(z) if c)
 join2=lambda y:y[:j]+(((-dot(z[:j]+z[j+1:],y))%3),)+y[j:]
 V4=list(product(range(3),repeat=4))
 J={join(x) for x in X if not dot(z,x)}
 IV4={x:i for i,x in enumerate(V4)}
 Pvs=[join(join2(x)) for x in V4]
 n=0;M=set()
 for per in permutations(range(6)):
  if tuple(i for i,y in enumerate(per) if p[y])!=tuple(i for i,y in enumerate(p) if y):continue
  def g(a):return tuple(a[i] for i in per)
  if any(supp(g(x)) not in T for x in Hill if not all(x)):continue
  for s in product((1,2),repeat=6):
   if s.count(2)%2 or len(set(s[i] for i,c in enumerate(p) if c))>1:continue
   def f(x):return tuple(a*b%3 for a,b in zip(s,g(x)))
   if {norm(f(x)) for x in J}!=J:continue
   Q=tuple(strip0(f(x)) for x in Pvs)
   assert all(not dot(z,y) for y in Q)
   M.add(tuple(IV4[y[:j]+y[j+1:]] for y in Q));n+=1
 assert len(M)==(32 if ty=='D' else 16)
 selected={}
 for r,Members in B0.items():
  W=[];coverage=set()
  for B in sorted(Members):
   if B in coverage:continue
   W.append(B);O={can(tuple(g[j] for j in B)) for g in M}
   assert O<=Members and not O&coverage
   coverage|=O
  assert coverage==Members;selected[r]=W
 B0=selected
 assert [len(w) for w in B0.values()][1:]==[3228,1213,299,71]
 print('left-translation-plus-stabilizer classes',ty,[len(w) for w in B0.values()],flush=True)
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
 cut=[] # allow arbitrary other 20-hyperplanes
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
 HH=set()
 for s0 in (1,2):
  for x in V5:
   HH.add(sum(1<<I5[add(x,a,s0)] for a in Base))
 HH=sorted(HH);Hcov=[0]*243
 for j,H in enumerate(HH):
  for x in bits(H):Hcov[x]|=1<<j
 print('all possible translated +/- Hill',len(HH),flush=True)
 def cover(W):
  R=(1<<len(HH))-1
  for i in bits(W):
   R&=Hcov[i]
   if not R:return 0
  return R

 lib.prep(ia(i for row in ADD for i in row),ia(NEG),ua(v for x in E for v in pk(x,2)),ia(A),len(A),len(SS),ua(v for x,q in SS for v in pk(x,4)),ia(q for x,q in SS),len(HH),ua(v for x in HH for v in pk(x,4)))
 lib.test.restype=ctypes.c_bool
 ct=Counter();lit0=0
 out=ua([0]*9)
 for r,W in B0.items():
  for B in sorted(W):
   lit0+=1
   if not lo<=lit0<=hi:continue
   bad=lib.test(ia(B),r,out)
   for name,val in zip(('nodes','near','whole D domain inside Hill','tail exact','Hill leaf'),out):ct[name]+=val
   if bad:
    a=sum(v<<(64*i) for i,v in enumerate(out[5:]))
    Y=[norm(b+(0,)) for b in C0]+[norm(V5[i]+(1,)) for i in bits(a)]
    assert len(Y)==43 and cap(Y)
    HHX=[{i for i,v in enumerate(Y) if not dot(u,v)} for u in P6]
    assert max(len(u&v) for u,v in combinations(HHX,2))<=8
    md=min(23-(a&v).bit_count() for v in HH)
    assert md>=3
    print('N125 TRUE H43 Delta20 alien',lit0,md,tuple(bits(a)),ct,flush=True)
    raise SystemExit(2)
   if lit0%1000==0:print('N125 H43 Delta20 progress',lit0,ct,flush=True)
 assert lit0==sum(map(len,B0.values()))
 print('N125 H43 Delta20 exact native finish',(lo,min(lit0,hi)),ct,flush=True)
assert sys.argv[1]=="--memfd"
bsize=23
lo,hi=map(int,sys.argv[2:4]) if len(sys.argv)>2 else (1,11165)
solve("D")
