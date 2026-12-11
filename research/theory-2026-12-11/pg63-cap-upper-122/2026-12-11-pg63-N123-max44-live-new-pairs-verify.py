#!/usr/bin/env python3
"""Exact local h46 check for the standalone local h46 structural theorem, N129 continuation. Python 3.10+ and GNU C++17.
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



from itertools import permutations
V4=list(product(range(3),repeat=4));N=81;P=projective(V4);IO={x:i for i,x in enumerate(V4)}
ADD=[[IO[add(a,b)] for b in V4] for a in V4];NEG=[IO[scale(2,a)] for a in V4]
THIRD=[[1<<NEG[ADD[i][j]] for j in range(N)] for i in range(N)]
FULL=(1<<N)-1
J0=[(0,1,4,8,13,17,23,25),(0,1,4,8,13,17,23,27),(0,1,4,8,13,17,24,28)]
V5=list(product(range(3),repeat=5));P5=projective(V5)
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


CPP="\n#include <bits/stdc++.h>\nusing namespace std;\nusing U=__uint128_t;\nstruct M{ uint64_t a[4]; M operator|(const M &r)const{return M{{a[0]|r.a[0],a[1]|r.a[1],a[2]|r.a[2],a[3]|r.a[3]}};} bool sub(const M &r)const{return !((a[0]&~r.a[0])|(a[1]&~r.a[1])|(a[2]&~r.a[2])|(a[3]&~r.a[3]));}\n inline int inter(const M &r)const {return __builtin_popcountll(a[0]&r.a[0])+__builtin_popcountll(a[1]&r.a[1])+__builtin_popcountll(a[2]&r.a[2])+__builtin_popcountll(a[3]&r.a[3]);}};\ninline M ct(int i){M t{};t.a[i>>6]=1ULL<<(i&63);return t;}\ninline int pc(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}\ninline U bt(int i){return U(1)<<i;}\ninline int tz(U x){return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}\ninline U wide(const uint64_t*p){return (U(p[1])<<64)|p[0];}\nconst U FULL=(U(1)<<81)-1;\nU E[81],TH[81][81],ban[81];\nint A[12],B[12],ADD[81][81],NEG[81],C[13],D[13],Hidx[500],Hn,Sq[11500],NS,NH,NA;\nM SS[11500],HH[500],W;\nU dcut[11500];\nvector<M> rows;\nuint64_t nodes,near0,skip0,leafs,skip1;\nint color(U p,int *I,int *R){int k=0,n=0;while(p){k++;U q=p;while(q){int j=tz(q);p^=bt(j);q&=~(bt(j)|E[j]);I[n]=j;R[n++]=k;}}return n;}\n\nstruct Dcuts {\n U e[81];\n vector<U> masks;\n vector<int> remain;\n vector<int> incident[81];\n};\nint dcolor(U p,const U* e,int *I,int *R){\n int k=0,n=0;while(p){\n  k++;U q=p;\n  while(q){\n   int j=tz(q);p^=bt(j);q&=~(bt(j)|e[j]);I[n]=j;R[n++]=k;\n  }\n }\n return n;\n}\nbool dtry(U p,int k,int l,M curr,Dcuts& z){\n if(!k){leafs++;rows.push_back(curr);return false;}\n if(pc(p)<k)return false;\n int I[81],R[81],n=dcolor(p,z.e,I,R);\n for(int h=n-1;h>=0&&R[h]>=k;h--){\n  int i=I[h];p^=bt(i);U q=p&z.e[i];\n  for(int j=0;j<l;j++)q&=~TH[i][D[j]];\n  if(pc(q)<k-1)continue;\n  for(int z0:z.incident[i]){\n   int r=--z.remain[z0];\n   assert(r>=0);\n   if(!r)q&=~z.masks[z0];\n  }\n  bool ok=pc(q)>=k-1;\n  if(ok){\n   for(int z0:z.incident[i]){\n    if(pc(q&~z.masks[z0])+z.remain[z0]<k-1){ok=false;break;}\n   }\n  }\n  if(ok){D[l]=i;if(dtry(q,k-1,l+1,curr|ct(3*NEG[i]+2),z))return true;}\n  for(int z0:z.incident[i])z.remain[z0]++;\n }\n return false;\n}\nbool ctry(U p,U d,int k,int l,int t,M w){\n nodes++;\n if(pc(d)<t)return false;\n if(!k){\n\n  int qi[81],qg[81],qn=color(d,qi,qg);\n  if(!qn || qg[qn-1]<t)return false;\n  near0++;\n  vector<pair<U,int>> pending;\n  for(int j=0;j<NS;j++){\n    int k=Sq[j]-w.inter(SS[j]);\n    if(k<0)return false;\n    if(k>=t)continue;\n    U y=d&dcut[j];\n    if(pc(y)<=k)continue;\n    if(pc(d&~y)+k<t)return false;\n    if(!k)d&=~y;\n    else pending.push_back({y,k});\n  }\n  if(pc(d)<t)return false;\n  for(auto &[y,k]:pending)y&=d;\n  sort(pending.begin(),pending.end());\n  Dcuts z;copy(E,E+81,z.e);\n  for(size_t j=0;j<pending.size();j++){\n   auto [y,k]=pending[j]; // the first row for a mask has its smallest rhs\n   if((j&&y==pending[j-1].first)||pc(y)<=k)continue;\n   if(pc(d&~y)+k<t)return false;\n   if(k==1){\n    for(U q=y;q;q&=q-1)z.e[tz(q)]&=~y;\n   }else{\n    int n=z.masks.size();z.masks.push_back(y);z.remain.push_back(k);\n    for(U q=y;q;q&=q-1)z.incident[tz(q)].push_back(n);\n   }\n  }\n  return dtry(d,t,0,w,z);\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i],zz=d&~ban[i];\n  if(pc(zz)<t)continue;\n  for(int j=0;j<l;j++)q&=~TH[i][C[j]];\n  C[l]=i;\n  if(ctry(q,zz,k-1,l+1,t,w|ct(3*i+1)))return true;\n }\n return false;\n}\nextern \"C\" void prep(const int*a,const int*z,const uint64_t*e,const int*b,int na,int ns,const uint64_t*m,const int*q,int nh,const uint64_t*h){\n NS=ns;NH=nh;NA=na;\n for(int i=0;i<NS;i++){Sq[i]=q[i];for(int j=0;j<4;j++)SS[i].a[j]=m[4*i+j];}\n for(int i=0;i<NH;i++)for(int j=0;j<4;j++)HH[i].a[j]=h[4*i+j];\n for(int i=0;i<NA;i++)A[i]=b[i];\n for(int i=0;i<81;i++)NEG[i]=z[i];\n for(int i=0;i<NS;i++){\n  U t=0;\n  for(int j=0;j<81;j++){int a=3*NEG[j]+2;if(((SS[i].a[a>>6]>>(a&63))&1))t|=bt(j);}\n  dcut[i]=t;\n }\n for(int i=0;i<81;i++){\n  E[i]=wide(e+2*i);\n  for(int j=0;j<81;j++){\n   ADD[i][j]=a[i*81+j];TH[i][j]=bt(NEG[ADD[i][j]]);\n  }\n }\n}\nextern \"C\" bool test(const int*b,int r,uint64_t* out){\n U p=FULL,d=FULL;M w{};\n for(int j=0;j<r;j++){B[j]=b[j];w=w|ct(3*b[j]);}\n Hn=0;\n for(int j=0;j<NH;j++)if(w.sub(HH[j]))Hidx[Hn++]=j;\n for(int i=0;i<NA;i++)for(int j=0;j<r;j++){p&=~bt(ADD[A[i]][B[j]]);d&=~bt(ADD[A[i]][NEG[B[j]]]);}\n for(int c=0;c<81;c++){\n  U s=0;for(int i=0;i<NA;i++)s|=bt(NEG[ADD[A[i]][c]]);\n  for(int j=0;j<r;j++)s|=bt(ADD[B[j]][c]);\n  ban[c]=s;\n }\n nodes=near0=skip0=leafs=skip1=0;\n bool bad=false;\n for(int s=(28-r)/2;s<=min(r,27-r);s++){\n  if(ctry(p,d,s,0,27-r-s,w)){bad=true;break;}\n }\n out[0]=nodes;out[1]=near0;out[2]=skip0;out[3]=leafs;out[4]=skip1;\n if(bad)for(int j=0;j<4;j++)out[5+j]=W.a[j];\n return bad;\n}\n\nextern \"C\" void reset(){rows.clear();}\nextern \"C\" uint64_t length(){return rows.size();}\nextern \"C\" const uint64_t *data(){return rows.empty()?nullptr:rows[0].a;}\n\nusing X=M;\nX EG[243],FID{{~0ULL,~0ULL,~0ULL,(1ULL<<51)-1}};\nint SUM[243][243],DIF[243][243],NE[243];\ninline X band(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=y.a[i];return x;}\ninline X cut(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=~y.a[i];return x;}\ninline void merge(X&x,const X&y){for(int i=0;i<4;i++)x.a[i]|=y.a[i];}\ninline int pop(X x){return x.inter(FID);}\ninline bool nz(const X&x){return x.a[0]|x.a[1]|x.a[2]|x.a[3];}\ninline int popfirst(X &x){\n for(int i=0;i<4;i++)if(x.a[i]){int j=__builtin_ctzll(x.a[i]);x.a[i]&=x.a[i]-1;return 64*i+j;}abort();\n}\nint cu(X p,int*I,int*U){\n int n=0,k=0;\n while(nz(p)){k++;X r=p;while(nz(r)){int i=popfirst(r);p.a[i>>6]^=1ULL<<(i&63);r=cut(r,EG[i]);I[n]=i;U[n++]=k;}}\n return n;\n}\nint sel[32];\nbool solv(X p,int k,int j){\n if(!k)return true;\n if(pop(p)<k)return false;\n int I[243],U[243],n=cu(p,I,U);\n for(int h=n-1;h>=0&&U[h]>=k;h--){\n  int i=I[h];p.a[i>>6]^=1ULL<<(i&63);\n  X q=band(p,EG[i]);\n  for(int l=0;l<j;l++){int a=NE[SUM[sel[l]][i]];q.a[a>>6]&=~(1ULL<<(a&63));}\n  sel[j]=i;\n  if(solv(q,k-1,j+1))return true;\n }\n return false;\n}\nstruct Key {X a;int k; bool operator==(const Key&b)const{return k==b.k&&equal(a.a,a.a+4,b.a.a);}};\nuint64_t pp(uint64_t v){v=(v^(v>>30))*0xbf58476d1ce4e5b9UL;v=(v^(v>>27))*0x94d049bb133111ebUL;return v^(v>>31);}\nstruct Hash {size_t operator()(const Key&a)const{\n return pp(a.a.a[0]+3*a.k)^pp(a.a.a[1]+23*a.k)^pp(a.a.a[2]+13*a.k)^pp(a.a.a[3]+5*a.k);\n}};\nunordered_map<Key,bool,Hash> memo;\nbool testcap(const X&p,int n){\n if(pop(p)<n)return false;\n Key k{p,n};auto j=memo.find(k);if(j!=memo.end())return j->second;\n bool ok=solv(p,n,0);if(memo.size()<1000000)memo.emplace(k,ok);return ok;\n}\n\nX stripes[3];\nbool canStripe(const X &x){\n for(int i=0;i<3;i++)if(pop(band(x,stripes[i]))<9)return false;\n return true;\n}\nbool balcap(const X &x,int k){\n for(int i=0;i<3;i++)if(!testcap(band(x,stripes[i]),9))return false;\n return testcap(x,k);\n}\nextern \"C\" void mprep(const int *s,const int*d,const int*n,const uint64_t*e){\n for(X &x:stripes)x=X{};\n for(int i=0;i<243;i++){\n  merge(stripes[i%3],ct(i));\n  NE[i]=n[i];for(int j=0;j<4;j++)EG[i].a[j]=e[4*i+j];\n  for(int j=0;j<243;j++){SUM[i][j]=s[243*i+j];DIF[i][j]=d[243*i+j];}\n }\n}\nextern \"C\" void mverify(const int*L,int n,int p,const int*R,int m,int q,const int*T,int N,uint64_t*out){\n memo.clear();\n for(int i=0;i<8;i++)out[i]=0;\n for(int j=0;j<m;j++){\n  X bup[243]{},bdn[243]{};\n  for(int u=0;u<243;u++)for(int z=0;z<q;z++){\n   int v=R[q*j+z];merge(bup[u],ct(SUM[u][v]));merge(bdn[u],ct(DIF[u][v]));\n  }\n  for(int i=0;i<n;i++){\n   X a=FID,b=FID;\n   for(int z=0;z<p;z++){\n    int u=L[p*i+z];a=cut(a,bup[u]);b=cut(b,bdn[u]);\n   }\n   int x=pop(a),y=pop(b);bool raw=false;\n   for(int h=0;h<N;h++){\n    int s=T[2*h],t=T[2*h+1];\n    if(x<s||y<t||!canStripe(a)||!canStripe(b))continue;\n    raw=true;\n    if((x-s<=y-t)?(balcap(a,s)&&balcap(b,t)):(balcap(b,t)&&balcap(a,s))){\n      out[2]++;\n      if(out[2]==1){out[3]=i;out[4]=j;out[5]=x;out[6]=y;out[7]=h;}\n      break;\n    }\n   }\n   out[0]+=raw;\n  }\n }\n out[1]=memo.size();\n}\n"
import os, sys, subprocess, ctypes
from pathlib import Path
from tempfile import TemporaryDirectory
assert __debug__, "Do not run with -O."
assert sys.argv[1]=="--memfd"
REPS=[1,2,5,7,8,11,13,14,16,17,19,21,23,29,31,33,34,38,40,41,47,50,52,57,65,66,67,72,82,101,104,105,106,107,108,109,111,112,114,119,122,125,127,131,141,142,145,147,151,195,240,242,243,244,246,247,249,250,251,252,256,260,262,352,400,401,404,414,436,437,438,440,441,444]
WANTED=set(map(int,sys.argv[2:])) if len(sys.argv)>2 else set(REPS)
assert WANTED and WANTED<=set(REPS)
SEEN=set()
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



lib.test.restype=ctypes.c_bool
lib.length.restype=ctypes.c_uint64
lib.data.restype=ctypes.POINTER(ctypes.c_uint64)
out=ua([0]*9); voidu=ua([]); ctr=0
def allowed(A0=None):
 return
plus=add
neg=lambda a:scale(2,a)
SUB=[[IO[add(a,b,-1)] for b in V4] for a in V4]
can_rep=lambda A:min(tuple(sorted(SUB[x][i] for x in A)) for i in A)
def left_orbits(A,F):
 st=[];want=set(A)
 for M in Ms:
  R=[M[x] for x in A]
  for y in A:
   q=SUB[y][R[0]]
   if {ADD[x][q] for x in R}==want:st.append((M,q))
 assert st
 U=set(F);Z=set();L=[]
 for W in sorted(F):
  if W not in U:continue
  L.append(W);W0=[[] for _ in range(3)]
  for w in W:W0[w%3].append(w//3)
  W1=set()
  for M,q in st:
   B=[tuple(ADD[M[x]][ADD[0][0] if s==0 else q if s==1 else NEG[q]] for x in B0) for s,B0 in enumerate(W0)]
   for s0 in range(3):
    if len(B[s0])<max(map(len,B)):continue
    for eta in (1,2):
     ds=[(s-s0)*eta%3 for s in range(3)]
     if len(B[ds.index(1)])<len(B[ds.index(2)]):continue
     B0=[tuple(x if eta==1 else NEG[x] for x in T) for T in B]
     X=B0[s0];bc=can_rep(X)
     for t in (NEG[x] for x in X):
      if tuple(sorted(ADD[t][x] for x in X))!=bc:continue
      W1.add(tuple(sorted(3*ADD[t][x]+u for T,u in zip(B0,ds) for x in T)))
  assert W in W1 and W1<=U
  U-=W1;Z|=W1
 assert not U and len(Z)==len(F)
 return L,len(st)

VP5=tuple(v+(i,) for v in V4 for i in range(3));I5={v:i for i,v in enumerate(VP5)}
S5=ia(I5[plus(a,b)] for a in VP5 for b in VP5);D5=ia(I5[plus(a,b,-1)] for a in VP5 for b in VP5);N5=ia(I5[neg(a)] for a in VP5)
def paired(A,F,F2,targets,num,tag):
 K={norm(a+(0,)) for a in J}|{norm(V[a]+(1,)) for a in A}
 E5=[sum(1<<j for j,b in enumerate(VP5) if a!=b and norm(plus(a,b,-1)) not in K) for a in VP5]
 lib.mprep(S5,D5,N5,ua(v for x in E5 for v in pk(x,4)))
 L,ns=left_orbits(A,F)
 print('N126 absolute left orbits',num,tag,len(F),len(L),ns,flush=True)
 z=ua([0]*8);lib.mverify(ia(x for w in L for x in w),len(L),len(L[0]),ia(x for w in F2 for x in w),len(F2),len(F2[0]),ia(x for w in targets for x in w),len(targets),z)
 print('N126 H46 exact join',num,tag,len(L),len(F2),list(z),flush=True)
 if z[2]:
  print("N126 exact independent first hole witness",num,tag,L[z[3]],F2[z[4]],targets[z[7]],flush=True)
 return list(z)
for Jidx in J0:
 J={P[i] for i in Jidx}
 Jsort=sorted(J);E=[sum(1<<j for j,y in enumerate(V4) if i!=j and norm(add(x,y,-1)) not in J) for i,x in enumerate(V4)]
 # Polar masks for actual 19-point obstruction from a nine-solid anywhere in K18.
 cut=[]
 for u in projective(V4):
  H=[0,0,0];cap0=8-sum(dot(u,x)==0 for x in J)
  for i,v in enumerate(V4):H[dot(u,v)]|=1<<i
  cut.extend((x,cap0) for x in H)
 cut.sort(key=lambda p:p[1])
 def color(P0):
  ns=[];cs=[];k=0
  while P0:
   k+=1;W=P0
   while W:
    b=W&-W;i=b.bit_length()-1;P0^=b;W&=~(b|E[i]);ns.append(i);cs.append(k)
  return ns,cs
 def go(P0,k,L,W):
  if not k:
   if all((b&W).bit_count()<=q for b,q in cut):A.add(can(L))
   return
  if P0.bit_count()<k:return
  ns,cs=color(P0)
  for i,c in zip(reversed(ns),reversed(cs)):
   if c<k:return
   P0^=1<<i;bad=0
   for j in L:bad|=THIRD[i][j]
   go(P0&E[i]&~bad,k-1,L+[i],W|(1<<i))
 def can(A):return min(tuple(sorted(ADD[NEG[i]][j] for j in A)) for i in A)
 A=set();go(E[0],8,[0],1)
 M=set()
 for cols in permutations(Jsort,4):
  if rank3(list(cols))<4:continue
  for s in product((1,2),repeat=4):
   Q=[scale(c,x) for c,x in zip(s,cols)]
   f=lambda v:tuple(sum(x*y[j] for x,y in zip(v,Q))%3 for j in range(4))
   if {norm(f(a)) for a in J}==J:M.add(tuple(IO[f(v)] for v in V4))
 left=set(A);orbs=[]
 while left:
  B=min(left);Orb={can(tuple(g[i] for i in B)) for g in M}
  assert B in Orb and Orb<=left
  left-=Orb;orbs.append((B,len(Orb)))
 print('J8 K17',Jidx,len(A),len(M),len(orbs),Counter(w for B,w in orbs),flush=True)
 print('J8 first K orbit sequence',orbs[:4],flush=True)



 B9=set(A);A10=set(A)
 print('true H44 local B9',Jidx,len(B9),len(A10),flush=True)
 In={v:i for i,v in enumerate(P5)}
 HM=[]
 for u in P5:
  L=[0]*3
  for i,v in enumerate(V5):L[dot(u,v)]|=1<<i
  HM.append((u,L))
 SM=[]
 for i,u in enumerate(P5):
  for j,v in enumerate(P5[i+1:],i+1):
   if j>=min(In[norm(add(u,v))],In[norm(add(u,v,-1))]):continue
   L=[0]*9
   for k,x in enumerate(V5):L[3*dot(u,x)+dot(v,x)]|=1<<k
   SM.append((u,v,L))
 assert len(HM)==121 and len(SM)==1210
 pos=ia(i for row in ADD for i in row);neg=ia(NEG);e=ua(u for x in E for u in pk(x,2))
 BB=[(ia(L),len(L)) for L in (B9|A10)]
 for A0,m in orbs:
  ctr+=1
  if ctr not in WANTED:continue
  SEEN.add(ctr)
  Ms=M
  K=sorted({x+(0,) for x in J}|{V4[i]+(1,) for i in A0});assert len(K)==17
  cut=sorted([(x,17-sum(dot(u,v)==0 for v in K)) for u,L in HM for x in L]+[(x,8-sum(dot(u,y)==dot(v,y)==0 for y in K)) for u,v,L in SM for x in L],key=lambda c:c[1])
  ss=ua(u for x,c in cut for u in pk(x,4));sq=ia(c for x,c in cut)
  lib.prep(pos,neg,e,ia(A0),len(A0),len(cut),ss,sq,0,voidu)
  lib.reset();ct=Counter()
  for bi,(B,w) in enumerate(BB):
   assert not lib.test(B,w,out)
   if bi%1000==999:print("N126 max45 candidate bank progress",ctr,bi+1,lib.length(),ct,flush=True)
   for i,k in enumerate(('C nodes','C complete','all domain prunes','D leaves','Hill leaves')):ct[k]+=out[i]
  n=lib.length()
  print('N123 true H44 no9/no18 chart',ctr,Jidx,len(B9),len(A10),n,ct,flush=True)
  if n:
   ar=lib.data()
   F=sorted({tuple(bits(sum(ar[i+j]<<(64*j) for j in range(4)))) for i in range(0,4*n,4)})
   assert len(F)==n and all(len(x)==27 for x in F)
   for form in ((9,9,9),):
    G=[x for x in F if tuple(sorted(Counter(y%3 for y in x).values()))==form]
    if G:assert not paired(A0,G,G,((25,27),(26,26),(27,25)),ctr,f'N123 max44 K17/J8 true 9 strata {form}')[2]
assert ctr==959 and SEEN==WANTED
print('N123 max44 true K17 branches exact',sorted(SEEN),flush=True)
