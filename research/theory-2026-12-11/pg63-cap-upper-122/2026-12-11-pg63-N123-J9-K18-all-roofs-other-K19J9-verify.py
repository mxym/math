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

ORBCAN={}
def orbits(SS):
 SS=set(SS);out=[]
 while SS:
  L=min(SS);Ls={can_rep([M[j] for j in L]) for M in Ms}
  assert Ls<=SS
  SS-=Ls
  ORBCAN.update({x:L for x in Ls})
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
CPP="\n#include <bits/stdc++.h>\nusing namespace std;\nusing U=__uint128_t;\nstruct M{ uint64_t a[4]; M operator|(const M &r)const{return M{{a[0]|r.a[0],a[1]|r.a[1],a[2]|r.a[2],a[3]|r.a[3]}};} bool sub(const M &r)const{return !((a[0]&~r.a[0])|(a[1]&~r.a[1])|(a[2]&~r.a[2])|(a[3]&~r.a[3]));}\n inline int inter(const M &r)const {return __builtin_popcountll(a[0]&r.a[0])+__builtin_popcountll(a[1]&r.a[1])+__builtin_popcountll(a[2]&r.a[2])+__builtin_popcountll(a[3]&r.a[3]);}};\ninline M ct(int i){M t{};t.a[i>>6]=1ULL<<(i&63);return t;}\ninline int pc(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}\ninline U bt(int i){return U(1)<<i;}\ninline int tz(U x){return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}\ninline U wide(const uint64_t*p){return (U(p[1])<<64)|p[0];}\nconst U FULL=(U(1)<<81)-1;\nU E[81],TH[81][81],ban[81];\nint A[12],B[12],ADD[81][81],NEG[81],C[13],D[13],Hidx[500],Hn,Sq[11500],NS,NH,NA;\nM SS[11500],HH[500],W;\nvector<M> rows;\nuint64_t nodes,near0,skip0,leafs,skip1;\nint color(U p,int *I,int *R){int k=0,n=0;while(p){k++;U q=p;while(q){int j=tz(q);p^=bt(j);q&=~(bt(j)|E[j]);I[n]=j;R[n++]=k;}}return n;}\nbool dtry(U p,int k,int l,M w,M curr,int *keep,int nr){\n if(!k){\n  leafs++;\n  for(int i=0;i<nr;i++)if(curr.sub(HH[keep[i]])){skip1++;return false;}\n  for(int j=0;j<NS;j++)if(curr.inter(SS[j])>Sq[j])return false;\n  rows.push_back(curr);return false;\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i];\n  for(int j=0;j<l;j++)q&=~TH[i][D[j]];\n  D[l]=i;\n  if(dtry(q,k-1,l+1,w,curr|ct(3*NEG[i]+2),keep,nr))return true;\n }\n return false;\n}\nbool ctry(U p,U d,int k,int l,int t,M w){\n nodes++;\n if(pc(d)<t)return false;\n if(!k){\n  near0++;int ka[500],nr=0;\n  M w2=w;\n  for(U x=d;x;x&=x-1)w2=w2|ct(3*NEG[tz(x)]+2);\n  for(int j=0;j<Hn;j++)if(w.sub(HH[Hidx[j]])){\n   if(w2.sub(HH[Hidx[j]])){skip0++;return false;}\n   ka[nr++]=Hidx[j];\n  }\n  return dtry(d,t,0,w,w,ka,nr);\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i],zz=d&~ban[i];\n  if(pc(zz)<t)continue;\n  for(int j=0;j<l;j++)q&=~TH[i][C[j]];\n  C[l]=i;\n  if(ctry(q,zz,k-1,l+1,t,w|ct(3*i+1)))return true;\n }\n return false;\n}\nextern \"C\" void prep(const int*a,const int*z,const uint64_t*e,const int*b,int na,int ns,const uint64_t*m,const int*q,int nh,const uint64_t*h){\n NS=ns;NH=nh;NA=na;\n for(int i=0;i<NS;i++){Sq[i]=q[i];for(int j=0;j<4;j++)SS[i].a[j]=m[4*i+j];}\n for(int i=0;i<NH;i++)for(int j=0;j<4;j++)HH[i].a[j]=h[4*i+j];\n for(int i=0;i<NA;i++)A[i]=b[i];\n for(int i=0;i<81;i++)NEG[i]=z[i];\n for(int i=0;i<81;i++){\n  E[i]=wide(e+2*i);\n  for(int j=0;j<81;j++){\n   ADD[i][j]=a[i*81+j];TH[i][j]=bt(NEG[ADD[i][j]]);\n  }\n }\n}\nextern \"C\" bool test(const int*b,int r,uint64_t* out){\n U p=FULL,d=FULL;M w{};\n for(int j=0;j<r;j++){B[j]=b[j];w=w|ct(3*b[j]);}\n Hn=0;\n for(int j=0;j<NH;j++)if(w.sub(HH[j]))Hidx[Hn++]=j;\n for(int i=0;i<NA;i++)for(int j=0;j<r;j++){p&=~bt(ADD[A[i]][B[j]]);d&=~bt(ADD[A[i]][NEG[B[j]]]);}\n for(int c=0;c<81;c++){\n  U s=0;for(int i=0;i<NA;i++)s|=bt(NEG[ADD[A[i]][c]]);\n  for(int j=0;j<r;j++)s|=bt(ADD[B[j]][c]);\n  ban[c]=s;\n }\n nodes=near0=skip0=leafs=skip1=0;\n bool bad=false;\n for(int s=(28-r)/2;s<=min(r,27-r);s++){\n  if(ctry(p,d,s,0,27-r-s,w)){bad=true;break;}\n }\n out[0]=nodes;out[1]=near0;out[2]=skip0;out[3]=leafs;out[4]=skip1;\n if(bad)for(int j=0;j<4;j++)out[5+j]=W.a[j];\n return bad;\n}\n\nextern \"C\" void reset(){rows.clear();}\nextern \"C\" uint64_t length(){return rows.size();}\nextern \"C\" const uint64_t *data(){return rows.empty()?nullptr:rows[0].a;}\n\nusing X=M;\nX EG[243],FID{{~0ULL,~0ULL,~0ULL,(1ULL<<51)-1}};\nint SUM[243][243],DIF[243][243],NE[243];\ninline X band(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=y.a[i];return x;}\ninline X cut(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=~y.a[i];return x;}\ninline void merge(X&x,const X&y){for(int i=0;i<4;i++)x.a[i]|=y.a[i];}\ninline int pop(X x){return x.inter(FID);}\ninline bool nz(const X&x){return x.a[0]|x.a[1]|x.a[2]|x.a[3];}\ninline int popfirst(X &x){\n for(int i=0;i<4;i++)if(x.a[i]){int j=__builtin_ctzll(x.a[i]);x.a[i]&=x.a[i]-1;return 64*i+j;}abort();\n}\nint cu(X p,int*I,int*U){\n int n=0,k=0;\n while(nz(p)){k++;X r=p;while(nz(r)){int i=popfirst(r);p.a[i>>6]^=1ULL<<(i&63);r=cut(r,EG[i]);I[n]=i;U[n++]=k;}}\n return n;\n}\nint sel[32];\nbool solv(X p,int k,int j){\n if(!k)return true;\n if(pop(p)<k)return false;\n int I[243],U[243],n=cu(p,I,U);\n for(int h=n-1;h>=0&&U[h]>=k;h--){\n  int i=I[h];p.a[i>>6]^=1ULL<<(i&63);\n  X q=band(p,EG[i]);\n  for(int l=0;l<j;l++){int a=NE[SUM[sel[l]][i]];q.a[a>>6]&=~(1ULL<<(a&63));}\n  sel[j]=i;\n  if(solv(q,k-1,j+1))return true;\n }\n return false;\n}\nstruct Key {X a;int k; bool operator==(const Key&b)const{return k==b.k&&equal(a.a,a.a+4,b.a.a);}};\nuint64_t pp(uint64_t v){v=(v^(v>>30))*0xbf58476d1ce4e5b9UL;v=(v^(v>>27))*0x94d049bb133111ebUL;return v^(v>>31);}\nstruct Hash {size_t operator()(const Key&a)const{\n return pp(a.a.a[0]+3*a.k)^pp(a.a.a[1]+23*a.k)^pp(a.a.a[2]+13*a.k)^pp(a.a.a[3]+5*a.k);\n}};\nunordered_map<Key,bool,Hash> memo;\nbool testcap(const X&p,int n){\n if(pop(p)<n)return false;\n Key k{p,n};auto j=memo.find(k);if(j!=memo.end())return j->second;\n bool ok=solv(p,n,0);if(memo.size()<1000000)memo.emplace(k,ok);return ok;\n}\n\nX stripes[3];\nbool canStripe(const X &x,int k){\n int n=0;\n for(int i=0;i<3;i++)n+=min(9,pop(band(x,stripes[i])));\n return n>=k;\n}\nbool balcap(const X &x,int k){\n int n=0;\n for(int i=0;i<3;i++){\n  X y=band(x,stripes[i]);\n  for(int h=9;h>=7;h--)if(testcap(y,h)){n+=h;break;}\n }\n if(n<k)return false;\n return testcap(x,k);\n}\nextern \"C\" void mprep(const int *s,const int*d,const int*n,const uint64_t*e){\n for(X &x:stripes)x=X{};\n for(int i=0;i<243;i++){\n  merge(stripes[i%3],ct(i));\n  NE[i]=n[i];for(int j=0;j<4;j++)EG[i].a[j]=e[4*i+j];\n  for(int j=0;j<243;j++){SUM[i][j]=s[243*i+j];DIF[i][j]=d[243*i+j];}\n }\n}\nextern \"C\" void mverify(const int*L,int n,int p,const int*R,int m,int q,const int*T,int N,uint64_t*out){\n memo.clear();\n for(int i=0;i<8;i++)out[i]=0;\n for(int j=0;j<m;j++){\n  X bup[243]{},bdn[243]{};\n  for(int u=0;u<243;u++)for(int z=0;z<q;z++){\n   int v=R[q*j+z];merge(bup[u],ct(SUM[u][v]));merge(bdn[u],ct(DIF[u][v]));\n  }\n  for(int i=0;i<n;i++){\n   X a=FID,b=FID;\n   for(int z=0;z<p;z++){\n    int u=L[p*i+z];a=cut(a,bup[u]);b=cut(b,bdn[u]);\n   }\n   int x=pop(a),y=pop(b);bool raw=false;\n   for(int h=0;h<N;h++){\n    int s=T[2*h],t=T[2*h+1];\n    if(x<s||y<t||!canStripe(a,s)||!canStripe(b,t))continue;\n    raw=true;\n    if((x-s<=y-t)?(balcap(a,s)&&balcap(b,t)):(balcap(b,t)&&balcap(a,s))){\n      out[2]++;\n      if(out[2]==1){out[3]=i;out[4]=j;out[5]=x;out[6]=y;out[7]=h;}\n      break;\n    }\n   }\n   out[0]+=raw;\n  }\n }\n out[1]=memo.size();\n}\n"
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


lib.prep.argtypes=[ctypes.POINTER(ctypes.c_int),ctypes.POINTER(ctypes.c_int),ctypes.POINTER(ctypes.c_uint64),ctypes.POINTER(ctypes.c_int),ctypes.c_int,ctypes.c_int,ctypes.POINTER(ctypes.c_uint64),ctypes.POINTER(ctypes.c_int),ctypes.c_int,ctypes.POINTER(ctypes.c_uint64)]
lib.test.restype=ctypes.c_bool
lib.length.restype=ctypes.c_uint64
lib.data.restype=ctypes.POINTER(ctypes.c_uint64)
U9=ua([0]*9);voidu=ua([]);voidi=ia([])
B0=[(ia(B),len(B)) for B in sorted(B9)]
base_a=ia(i for row in ADD for i in row);base_n=ia(NEG);base_e=ua(v for x in E for v in pk(x,2))
def all46(A):
 lib.prep(base_a,base_n,base_e,ia(A),len(A),0,voidu,voidi,0,voidu)
 lib.reset();ct=Counter()
 for B,k in B0:
  assert not lib.test(B,k,U9)
  for name,v in zip(('nodes','C ready','skip0','D leaves','skip1'),U9):ct[name]+=v
 n=lib.length();assert n==ct['D leaves']
 d=lib.data()
 P=sorted({tuple(bits(sum(d[i+j]<<(64*j) for j in range(4)))) for i in range(0,4*n,4)})
 for L in P:
  assert len(L)==27 and sorted(Counter(q%3 for q in L).values()) in ([7,10,10],[8,9,10],[9,9,9])
 return P,ct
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

V5=tuple(v+(i,) for v in V for i in range(3));I5={v:i for i,v in enumerate(V5)}
S5=ia(I5[plus(a,b)] for a in V5 for b in V5);D5=ia(I5[plus(a,b,-1)] for a in V5 for b in V5);N5=ia(I5[neg(a)] for a in V5)
def paired(A,F,F2,targets,num,tag):
 K={norm(a+(0,)) for a in J}|{norm(V[a]+(1,)) for a in A}
 E5=[sum(1<<j for j,b in enumerate(V5) if a!=b and norm(plus(a,b,-1)) not in K) for a in V5]
 lib.mprep(S5,D5,N5,ua(v for x in E5 for v in pk(x,4)))
 L,ns=left_orbits(A,F)
 print('N127 absolute left orbits',num,tag,len(F),len(L),ns,flush=True)
 z=ua([0]*8);lib.mverify(ia(x for w in L for x in w),len(L),len(L[0]),ia(x for w in F2 for x in w),len(F2),len(F2[0]),ia(x for w in targets for x in w),len(targets),z)
 print('N127 H46 exact join',num,tag,len(L),len(F2),list(z),flush=True)
 if z[2]:
  print("N127 exact independent first hole witness",num,tag,L[z[3]],F2[z[4]],targets[z[7]],flush=True)
 return list(z)

OO9=orbits(B9)
assert sum(m for A,m in OO9)==19968
print('N126 actual normalized K18/J9 chart count',len(OO9),'orbit hist',Counter(m for A,m in OO9),flush=True)
REPS=[0,1,2,3,5,7,8,9,11,12,13,14,16,17,18,20,22,23,24,25,26,27,30,31,32,33,35,36,37,38,40,41,43,44,46,47,50,51,56,57,63,64,66,67,68,69,70,72,74,76,77,78,79,80,81,82,83,84,85,86,87,88,89,91,92,95,102,103,104,105,106,107,113,118]

TRANSPORT={4:3,6:5,10:3,15:12,19:9,21:13,28:26,29:14,34:26,39:32,42:37,45:36,48:5,49:5,52:30,53:50,54:35,55:31,58:40,59:41,60:46,61:2,62:32,65:23,71:44,73:72,75:64,90:13,93:92,94:26,96:91,97:91,98:92,99:7,100:87,101:85,108:86,109:107,110:86,111:84,112:89,114:113,115:33,116:81,117:66,119:47}
assert set(TRANSPORT)|set(REPS)==set(range(120)) and not(set(TRANSPORT)&set(REPS))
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
assert dict((i,j) for i,j,M in MAPS)==TRANSPORT
K18s=[{norm(a+(0,)) for a in J}|{norm(V[u]+(1,)) for u in A} for A,w in OO9]
for i,j,M in MAPS:
 assert rank3(M)==5 and j in REPS
 assert {norm(tuple(sum(v[k]*M[k][l] for k in range(5))%3 for l in range(5))) for v in K18s[i]}==K18s[j]

chosen=tuple(map(int,sys.argv[2:])) or tuple(REPS)
assert len(set(chosen))==len(chosen) and set(chosen)<=set(REPS)
dp=lambda x,y:sum(a*b for a,b in zip(x,y))%3
P6=[p for p in product(range(3),repeat=6) if any(p) and norm(p)==p]
I6={p:i for i,p in enumerate(P6)};assert len(P6)==364
H=[sum(1<<i for i,p in enumerate(P6) if not dp(p,q)) for q in P6]

C6=r"""
#include <array>
#include <vector>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <cstdint>
using namespace std;
using I=uint64_t;
using B=array<I,6>;
B cut(B p,const B&q){for(int i=0;i<6;i++)p[i]&=q[i];return p;}
int n(B b){int k=0;for(I z:b)k+=__builtin_popcountll(z);return k;}
extern "C" void verify(const I*hh,const I*CAP,int m,I*out){
 array<B,364> H;
 for(int j=0;j<364;j++)copy_n(hh+6*j,6,H[j].begin());
 fill_n(out,7,0);
 for(int r=0;r<m;r++){
  B cap;copy_n(CAP+6*r,6,cap.begin());assert(n(cap)==45);
  array<B,364>K;
  vector<int> n19;
  for(int i=0;i<364;i++){K[i]=cut(H[i],cap);if(n(K[i])>=19)n19.push_back(i);}
  bool yes=false;int aa=-1,bb=-1;
  for(int a:n19){for(int b=0;b<364;b++)if(a!=b && n(cut(K[a],K[b]))>=9){yes=true;aa=a;bb=b;break;}if(yes)break;}
  if(yes){
   if(!out[0]){out[3]=aa;out[4]=bb;out[5]=n(K[aa]);out[6]=n(cut(K[aa],K[bb]));}
   out[0]++;
  }else{if(!out[1])out[2]=r;out[1]++;}
 }
}
"""
fdx=os.memfd_create("h45roof-obj");fdy=os.memfd_create("h45roof-shared")
ox=f"/proc/self/fd/{fdx}";oy=f"/proc/self/fd/{fdy}"
subprocess.run(["g++","-O3","-pipe","-mpopcnt","-std=c++17","-fPIC","-c","-x","c++","-","-o",ox],input=C6.encode(),check=True,pass_fds=(fdx,))
subprocess.run(["ld","-shared",gccfile("crtbeginS.o"),ox,gccfile("libstdc++.so"),gccfile("crtendS.o"),"-o",oy],check=True,pass_fds=(fdx,fdy))
cl=ctypes.CDLL(oy);cl.verify.argtypes=[ctypes.POINTER(ctypes.c_uint64),ctypes.POINTER(ctypes.c_uint64),ctypes.c_int,ctypes.POINTER(ctypes.c_uint64)]
HH=ua(w for x in H for w in pk(x,6))
def scalar(R,j):
 return {norm(p+(0,)) for p in K18s[j]}|{norm(V[f//3]+(f%3,1)) for f in R}
result=[]
for j in chosen:
 A,w=OO9[j];F,T=all46(A)
 if not F:
  print("N123 all roofs empty",j,flush=True);continue
 K=sum(1<<I6[norm(p+(0,))] for p in K18s[j])
 Z=[K+sum(1<<I6[norm(V[f//3]+(f%3,1))] for f in R) for R in F]
 out=ua([0]*7);cl.verify(HH,ua(w for z in Z for w in pk(z,6)),len(Z),out)
 assert sum(out[:2])==len(Z)
 if out[1]:
  result.append((j,out[1]))
  W=scalar(F[out[2]],j)
  assert not any(len(B)>=19 and any(q!=p and sum(not dp(q,x) for x in B)>=9 for q in P6) for p in P6 if (B:=[x for x in W if not dp(p,x)]))
 else:
  C=scalar(F[0],j);assert len(C)==45
  assert not any(norm(plus(x,y,s)) in C for x,y in combinations(C,2) for s in (1,2))
  p,q=P6[out[3]],P6[out[4]]
  KK={x for x in C if not dp(x,p)};JJ={x for x in KK if not dp(x,q)}
  assert p!=q and len(KK)==out[5]>=19 and len(JJ)==out[6]>=9
  if j in (103,104,106):
   print("N123 explicit cap roof witness",j,F[0],p,q,sorted(JJ),flush=True)
 print("N123 actual roof other-K19/J9",j,len(F),list(out),F[out[2]] if out[1] else None,flush=True)
print("N123 actual roof finish",chosen,"live",result,flush=True)
