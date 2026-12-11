#!/usr/bin/env python3
"""N=131 exact Delta negative holes for the four hmax51 intact-cut cases.
Use Python 3.10+ stdlib without -O. No external data.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 132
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
from itertools import permutations
def maps(typ):
 p=(0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1)
 k=next(i for i,c in enumerate(p) if c); out=[]
 X,A,U=model(p); I={a:i for i,a in enumerate(A)}
 def ins(u):return u[:k]+((1-dot(p[:k]+p[k+1:],u))%3,)+u[k:]
 At=[ins(a) for a in A]
 for per in permutations(range(6)):
  ps=tuple(sorted(i for i,j in enumerate(per) if p[j]))
  if ps!=tuple(i for i,j in enumerate(p) if j):continue
  def perm(x):return tuple(x[j] for j in per)
  if any(supp(perm(u)) not in T for u in Hill if not all(u)):continue
  for s in product((1,2),repeat=6):
   if s.count(2)%2:continue
   if len({s[i] for i in ps})>1:continue
   new=[tuple(s[k]*v*s[i]%3 for i,v in enumerate(perm(u))) for u in At]
   assert all(dot(p,a)==1 for a in new)
   out.append(tuple(I[a[:k]+a[k+1:]] for a in new))
 return sorted(set(out))
def rmorbs(mps,r):
 T=[[comb(a,b) for b in range(r+1)] for a in range(36)]
 def key(S):return sum(T[x][j] for j,x in enumerate(S,1))
 N=comb(36,r);seen=bytearray(N)
 total=0
 for L in combinations(range(36),r):
  k=key(L)
  if seen[k]:continue
  orbit={key(sorted(p[j] for j in L)) for p in mps}
  assert k in orbit and not any(seen[v] for v in orbit)
  for v in orbit:seen[v]=1
  total+=len(orbit)
  yield L,len(orbit)
 assert total==N

CPP="\n#include <bits/stdc++.h>\nusing namespace std;\nusing U=uint64_t;\nstruct M{U a[4];int inter(const M& m) const{int z=0;for(int i=0;i<4;i++)z+=__builtin_popcountll(a[i]&m.a[i]);return z;}};\ninline M ct(int i){M x{};x.a[i>>6]=1ULL<<(i&63);return x;}\nusing X=M;\nX EG[243],FID{{~0ULL,~0ULL,~0ULL,(1ULL<<51)-1}};\nint SUM[243][243],DIF[243][243],NE[243];\ninline X band(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=y.a[i];return x;}\ninline X cut(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=~y.a[i];return x;}\ninline void merge(X&x,const X&y){for(int i=0;i<4;i++)x.a[i]|=y.a[i];}\ninline int pop(X x){return x.inter(FID);}\ninline bool nz(const X&x){return x.a[0]|x.a[1]|x.a[2]|x.a[3];}\ninline int popfirst(X &x){\n for(int i=0;i<4;i++)if(x.a[i]){int j=__builtin_ctzll(x.a[i]);x.a[i]&=x.a[i]-1;return 64*i+j;}abort();\n}\nint cu(X p,int*I,int*U){\n int n=0,k=0;\n while(nz(p)){k++;X r=p;while(nz(r)){int i=popfirst(r);p.a[i>>6]^=1ULL<<(i&63);r=cut(r,EG[i]);I[n]=i;U[n++]=k;}}\n return n;\n}\nint sel[32];\nbool solv(X p,int k,int j){\n if(!k)return true;\n if(pop(p)<k)return false;\n int I[243],U[243],n=cu(p,I,U);\n for(int h=n-1;h>=0&&U[h]>=k;h--){\n  int i=I[h];p.a[i>>6]^=1ULL<<(i&63);\n  X q=band(p,EG[i]);\n  for(int l=0;l<j;l++){int a=NE[SUM[sel[l]][i]];q.a[a>>6]&=~(1ULL<<(a&63));}\n  sel[j]=i;\n  if(solv(q,k-1,j+1))return true;\n }\n return false;\n}\n\nU PP[243],NN[243],MOLD[243],TOLD[243][243];\nint TP[243][243],idold[243],rest[243],Nold;\nunordered_set<U> seen;\nconst U pairs=0x5555555555ULL,F=0xfffffffffULL;\nint have,need,target,save[32],A[36],outC[23],outD[23];\nU curR;\nusing ENT=pair<int,U>;\nU cand,searched,goodraw,independent,full,nodes,mp;\nint Csize,Dsize,csave[32];\nX BanD[243],PD;\nbool lex(X p,X d,int n,int m,int l){\n if(!n)return solv(d,m,0);\n if(pop(p)<n || pop(d)<m)return false;\n int I[243],W[243],k=cu(p,I,W);\n for(int zi=k-1;zi>=0&&W[zi]>=n;zi--){\n  int x=I[zi];p.a[x>>6]^=1ULL<<(x&63);\n  X q=band(p,EG[x]),e=cut(d,BanD[x]);\n  for(int j=0;j<l;j++){int t=TP[x][csave[j]];q.a[t>>6]&=~(1ULL<<(t&63));}\n  csave[l]=x;\n  if(lex(q,e,n-1,m,l+1))return true;\n }\n return false;\n}\nvoid check(U S){\n if(!seen.insert(S).second)return;\n searched++;\n X p{},q{};\n for(int i=0;i<243;i++){\n  if(!(PP[i]&~S))merge(p,ct(i));\n  if(!(NN[i]&~S))merge(q,ct(i));\n }\n int np=min(22,pop(p)),nq=min(22,pop(q));\n if(np+nq<target)return;\n int I[243],W[243],k=cu(q,I,W);nq=min(nq,W[k-1]);\n if(np+nq<target)return;\n k=cu(p,I,W);np=min(np,W[k-1]);\n if(np+nq<target)return;\n goodraw++;\n for(int n=target-nq;n<=np;n++){\n  int m=target-n;\n  if(!solv(q,m,0)||!solv(p,n,0))continue;\n  independent++;\n  for(int i=0;i<243;i++){\n   BanD[i]=X{};\n   for(int l=0;l<36;l++){\n    if(!(curR>>l&1))merge(BanD[i],ct(NE[SUM[A[l]][i]]));\n    if(!(S>>l&1))merge(BanD[i],ct(SUM[A[l]][i]));\n   }\n  }\n  if(lex(p,q,n,m,0)){full++;mp=S;Csize=n;Dsize=m;}\n }\n}\nvoid sup(U p,U x,int k){\n if(!k){check(x);return;}\n while(__builtin_popcountll(p)>=k){\n  U y=p&-p;p^=y;sup(p,x|y,k-1);\n }\n}\ninline int block(U x){return __builtin_popcountll(x&(x>>1)&pairs);}\nvoid visit(const vector<ENT> &P,U S,U bad,int j){\n nodes++;\n int m=20-block(bad);\n if(j+m>=need){cand++;sup(F^S,S,have-__builtin_popcountll(S));return;}\n int k=P.size();\n if(j+m+k<need)return;\n for(int a=0;a<k&&j+m+k-a>=need;a++){\n  int x=P[a].first;U ss=S|P[a].second,bb=bad|MOLD[x];\n  X u=EG[x];\n  for(int i=0;i<j;i++){\n   int y=save[i],t=TP[x][y];bb|=TOLD[x][y];u.a[t>>6]&=~(1ULL<<(t&63));\n  }\n  if(j+1+20-block(bb)+k-a-1<need)continue;\n  vector<ENT>Q;Q.reserve(k-a-1);\n  for(int b=a+1;b<k;b++){\n   int y=P[b].first;U y0=ss|P[b].second;\n   if((u.a[y>>6]>>(y&63)&1)&&__builtin_popcountll(y0)<=have)Q.push_back({y,y0});\n  }\n  save[j]=x;\n  visit(Q,ss,bb,j+1);\n }\n}\nextern \"C\" void init(const int *s,const int *n,const U*e,const int *id,const int *a){\n for(int i=0;i<36;i++)A[i]=a[i];\n Nold=0;\n for(int i=0;i<243;i++){\n  NE[i]=n[i];idold[i]=id[i];\n  if(id[i]<0)rest[Nold++]=i;\n  for(int j=0;j<4;j++)EG[i].a[j]=e[4*i+j];\n  for(int j=0;j<243;j++){SUM[i][j]=s[243*i+j];}\n }\n assert(Nold==203);\n for(int i=0;i<243;i++){\n  MOLD[i]=0;\n  for(int j=0;j<243;j++){\n   int u=idold[j];if(u>=0&&!(EG[i].a[j>>6]>>(j&63)&1))MOLD[i]|=1ULL<<u;\n   int t=TP[i][j]=NE[SUM[i][j]],v=idold[t];TOLD[i][j]=v>=0?1ULL<<v:0;\n  }\n }\n}\nint hist[243];\nextern \"C\" void row(U R,int s,int targ,const U*p,const U*q,U*out){\n have=s;target=targ;need=target-22;curR=R;\n cand=searched=goodraw=independent=full=nodes=mp=0;Csize=Dsize=0;\n copy(p,p+243,PP);copy(q,q+243,NN);\n vector<ENT>P;\n for(int i=0;i<Nold;i++){int x=rest[i];if(__builtin_popcountll(NN[x])<=s)P.push_back({x,NN[x]});}\n seen.clear();\n visit(P,0,0,0);\n out[0]=nodes;out[1]=cand;out[2]=searched;out[3]=goodraw;out[4]=independent;out[5]=full;out[6]=mp;out[7]=Csize;out[8]=Dsize;\n}\n"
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

def pk(v,k):return [(v>>(64*j))&((1<<64)-1) for j in range(k)]
assert sys.argv[1]=='--memfd'
r,s=map(int,sys.argv[2:4])
lo,hi=map(int,sys.argv[4:6]) if len(sys.argv)>4 else (0,10**9)
assert (r,s) in ((5,7),(5,8),(6,6),(6,7))
X,A,U=model((0,0,0,0,0,1));I={v:i for i,v in enumerate(V)}
P=[{} for i in range(2)]
for sign,dict0 in zip((1,2),P):
 for i,a in enumerate(A):
  for j,b in enumerate(A):
   dict0.setdefault(I[add(a,b,sign)],[]).append((i,j))
N0=set(range(243))-set(P[1])
K=set(X)
assert N0=={I[scale(z,x)] for z in (1,2) for x in K}
Q=sorted((i,j) for i,j in combinations(N0,2) if norm(add(V[i],V[j],-1)) in K)
assert len(Q)==20 and {i for q in Q for i in q}==N0
D={i:j for j,i in enumerate(v for q in Q for v in q)}
EG=[sum(1<<j for j,y in enumerate(V) if x!=y and norm(add(x,y,-1)) not in K) for i,x in enumerate(V)]
lib.init(ia(I[add(x,y)] for x in V for y in V),ia(I[scale(2,v)] for v in V),ua(k for E in EG for k in pk(E,4)),ia(D.get(i,-1) for i in range(243)),ia(I[a] for a in A))
gs=maps("D");assert len(gs)==160
sums=[0]*6;weight=0;cn=0
for i,(R,o) in enumerate(rmorbs(gs,r)):
 if i>=hi:break
 if i<lo:continue
 Rh=set(R);req=[ua(sum(1<<j for a,j in d.get(k,()) if a not in Rh) for k in range(243)) for d in P]
 st=ua([0]*9)
 lib.row(ctypes.c_uint64(sum(1<<i for i in R)),s,31+r+s,*req,st)
 sums=[a+b for a,b in zip(sums,st)];weight+=o;cn+=1
 if st[3]:print('N123 raw reaching row',r,s,i,R,list(st),flush=True)
 assert not st[4], (r,s,i,R,list(st))
 assert not st[5], (r,s,i,R,list(st))
 if i%250==249 or st[5]:print("N123 large negative-first progress",r,s,i+1,cn,weight,sums,flush=True)
if lo==0 and hi>=10**9:
 assert (cn,weight)==((2544,376992) if r==5 else (12653,1947792))
print("N123 large negative-first finished",r,s,lo,hi,cn,weight,sums,flush=True)
