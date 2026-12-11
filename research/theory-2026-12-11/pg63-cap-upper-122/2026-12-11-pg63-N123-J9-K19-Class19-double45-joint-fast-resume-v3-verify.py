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

B9=set()
affind(E[0],8,[0],lambda U:B9.add(can_rep(U)))
assert len(B9)==19968
CPP="\n#include <bits/stdc++.h>\nusing namespace std;\nusing U=__uint128_t;\nstruct M{ uint64_t a[4]; M operator|(const M &r)const{return M{{a[0]|r.a[0],a[1]|r.a[1],a[2]|r.a[2],a[3]|r.a[3]}};} bool sub(const M &r)const{return !((a[0]&~r.a[0])|(a[1]&~r.a[1])|(a[2]&~r.a[2])|(a[3]&~r.a[3]));}\n inline int inter(const M &r)const {return __builtin_popcountll(a[0]&r.a[0])+__builtin_popcountll(a[1]&r.a[1])+__builtin_popcountll(a[2]&r.a[2])+__builtin_popcountll(a[3]&r.a[3]);}};\ninline M ct(int i){M t{};t.a[i>>6]=1ULL<<(i&63);return t;}\ninline int pc(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}\ninline U bt(int i){return U(1)<<i;}\ninline int tz(U x){return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}\ninline U wide(const uint64_t*p){return (U(p[1])<<64)|p[0];}\nconst U FULL=(U(1)<<81)-1;\nU E[81],TH[81][81],ban[81];\nint A[12],B[12],ADD[81][81],NEG[81],C[13],D[13],Hidx[500],Hn,Sq[11500],NS,NH,NA;\nM SS[11500],HH[500],W;\nvector<M> rows;\nuint64_t nodes,near0,skip0,leafs,skip1;\nint color(U p,int *I,int *R){int k=0,n=0;while(p){k++;U q=p;while(q){int j=tz(q);p^=bt(j);q&=~(bt(j)|E[j]);I[n]=j;R[n++]=k;}}return n;}\nbool dtry(U p,int k,int l,M w,M curr,int *keep,int nr){\n if(!k){\n  leafs++;\n  for(int i=0;i<nr;i++)if(curr.sub(HH[keep[i]])){skip1++;return false;}\n  for(int j=0;j<NS;j++)if(curr.inter(SS[j])>Sq[j])return false;\n  rows.push_back(curr);return false;\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i];\n  for(int j=0;j<l;j++)q&=~TH[i][D[j]];\n  D[l]=i;\n  if(dtry(q,k-1,l+1,w,curr|ct(3*NEG[i]+2),keep,nr))return true;\n }\n return false;\n}\nbool ctry(U p,U d,int k,int l,int t,M w){\n nodes++;\n if(pc(d)<t)return false;\n if(!k){\n  near0++;int ka[500],nr=0;\n  M w2=w;\n  for(U x=d;x;x&=x-1)w2=w2|ct(3*NEG[tz(x)]+2);\n  for(int j=0;j<Hn;j++)if(w.sub(HH[Hidx[j]])){\n   if(w2.sub(HH[Hidx[j]])){skip0++;return false;}\n   ka[nr++]=Hidx[j];\n  }\n  return dtry(d,t,0,w,w,ka,nr);\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i],zz=d&~ban[i];\n  if(pc(zz)<t)continue;\n  for(int j=0;j<l;j++)q&=~TH[i][C[j]];\n  C[l]=i;\n  if(ctry(q,zz,k-1,l+1,t,w|ct(3*i+1)))return true;\n }\n return false;\n}\nextern \"C\" void prep(const int*a,const int*z,const uint64_t*e,const int*b,int na,int ns,const uint64_t*m,const int*q,int nh,const uint64_t*h){\n NS=ns;NH=nh;NA=na;\n for(int i=0;i<NS;i++){Sq[i]=q[i];for(int j=0;j<4;j++)SS[i].a[j]=m[4*i+j];}\n for(int i=0;i<NH;i++)for(int j=0;j<4;j++)HH[i].a[j]=h[4*i+j];\n for(int i=0;i<NA;i++)A[i]=b[i];\n for(int i=0;i<81;i++)NEG[i]=z[i];\n for(int i=0;i<81;i++){\n  E[i]=wide(e+2*i);\n  for(int j=0;j<81;j++){\n   ADD[i][j]=a[i*81+j];TH[i][j]=bt(NEG[ADD[i][j]]);\n  }\n }\n}\nint TOTAL=27;\nextern \"C\" void setTotal(int x){TOTAL=x;}\nextern \"C\" bool test(const int*b,int r,uint64_t* out){\n U p=FULL,d=FULL;M w{};\n for(int j=0;j<r;j++){B[j]=b[j];w=w|ct(3*b[j]);}\n Hn=0;\n for(int j=0;j<NH;j++)if(w.sub(HH[j]))Hidx[Hn++]=j;\n for(int i=0;i<NA;i++)for(int j=0;j<r;j++){p&=~bt(ADD[A[i]][B[j]]);d&=~bt(ADD[A[i]][NEG[B[j]]]);}\n for(int c=0;c<81;c++){\n  U s=0;for(int i=0;i<NA;i++)s|=bt(NEG[ADD[A[i]][c]]);\n  for(int j=0;j<r;j++)s|=bt(ADD[B[j]][c]);\n  ban[c]=s;\n }\n nodes=near0=skip0=leafs=skip1=0;\n bool bad=false;\n for(int s=(TOTAL+1-r)/2;s<=min(r,TOTAL-r);s++){\n  if(ctry(p,d,s,0,TOTAL-r-s,w)){bad=true;break;}\n }\n out[0]=nodes;out[1]=near0;out[2]=skip0;out[3]=leafs;out[4]=skip1;\n if(bad)for(int j=0;j<4;j++)out[5+j]=W.a[j];\n return bad;\n}\n\nextern \"C\" void reset(){rows.clear();}\nextern \"C\" uint64_t length(){return rows.size();}\nextern \"C\" const uint64_t *data(){return rows.empty()?nullptr:rows[0].a;}\n\nusing X=M;\nX EG[243],FID{{~0ULL,~0ULL,~0ULL,(1ULL<<51)-1}};\nint SUM[243][243],DIF[243][243],NE[243];\ninline X band(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=y.a[i];return x;}\ninline X cut(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=~y.a[i];return x;}\ninline void merge(X&x,const X&y){for(int i=0;i<4;i++)x.a[i]|=y.a[i];}\ninline int pop(X x){return x.inter(FID);}\ninline bool nz(const X&x){return x.a[0]|x.a[1]|x.a[2]|x.a[3];}\ninline int popfirst(X &x){\n for(int i=0;i<4;i++)if(x.a[i]){int j=__builtin_ctzll(x.a[i]);x.a[i]&=x.a[i]-1;return 64*i+j;}abort();\n}\nint cu(X p,int*I,int*U){\n int n=0,k=0;\n while(nz(p)){k++;X r=p;while(nz(r)){int i=popfirst(r);p.a[i>>6]^=1ULL<<(i&63);r=cut(r,EG[i]);I[n]=i;U[n++]=k;}}\n return n;\n}\nint sel[32];\nbool solv(X p,int k,int j){\n if(!k)return true;\n if(pop(p)<k)return false;\n int I[243],U[243],n=cu(p,I,U);\n for(int h=n-1;h>=0&&U[h]>=k;h--){\n  int i=I[h];p.a[i>>6]^=1ULL<<(i&63);\n  X q=band(p,EG[i]);\n  for(int l=0;l<j;l++){int a=NE[SUM[sel[l]][i]];q.a[a>>6]&=~(1ULL<<(a&63));}\n  sel[j]=i;\n  if(solv(q,k-1,j+1))return true;\n }\n return false;\n}\nstruct Key {X a;int k; bool operator==(const Key&b)const{return k==b.k&&equal(a.a,a.a+4,b.a.a);}};\nuint64_t pp(uint64_t v){v=(v^(v>>30))*0xbf58476d1ce4e5b9UL;v=(v^(v>>27))*0x94d049bb133111ebUL;return v^(v>>31);}\nstruct Hash {size_t operator()(const Key&a)const{\n return pp(a.a.a[0]+3*a.k)^pp(a.a.a[1]+23*a.k)^pp(a.a.a[2]+13*a.k)^pp(a.a.a[3]+5*a.k);\n}};\nunordered_map<Key,bool,Hash> memo;\nuint64_t solved;\nbool testcap(const X&p,int n){\n if(pop(p)<n)return false;\n Key k{p,n};auto j=memo.find(k);if(j!=memo.end())return j->second;\n solved++; bool ok=solv(p,n,0); if(memo.size()<1000000)memo.emplace(k,ok);return ok;\n}\nextern \"C\" void mprep(const int *s,const int*d,const int*n,const uint64_t*e){\n for(int i=0;i<243;i++){\n  NE[i]=n[i];for(int j=0;j<4;j++)EG[i].a[j]=e[4*i+j];\n  for(int j=0;j<243;j++){SUM[i][j]=s[243*i+j];DIF[i][j]=d[243*i+j];}\n }\n}\nextern \"C\" void mverify(const int*L,int n,int p,const int*R,int m,int q,const int*T,int N,uint64_t*out){\n memo.clear();solved=0;\n for(int i=0;i<8;i++)out[i]=0;\n for(int j=0;j<m;j++){\n  X bup[243]{},bdn[243]{};\n  for(int u=0;u<243;u++)for(int z=0;z<q;z++){\n   int v=R[q*j+z];merge(bup[u],ct(SUM[u][v]));merge(bdn[u],ct(DIF[u][v]));\n  }\n  for(int i=0;i<n;i++){\n   X a=FID,b=FID;\n   for(int z=0;z<p;z++){\n    int u=L[p*i+z];a=cut(a,bup[u]);b=cut(b,bdn[u]);\n   }\n   int x=pop(a),y=pop(b);bool raw=false;\n   for(int h=0;h<N;h++){\n    int s=T[2*h],t=T[2*h+1];\n    if(x<s||y<t)continue;\n    raw=true;\n    if((x-s<=y-t)?(testcap(a,s)&&testcap(b,t)):(testcap(b,t)&&testcap(a,s))){\n      out[2]++;\n      if(out[2]==1){out[3]=i;out[4]=j;out[5]=x;out[6]=y;out[7]=h;}\n      break;\n    }\n   }\n   out[0]+=raw;\n  }\n }\n out[1]=solved;\n}\n\nstruct DirectSlot { uint64_t a[4]; bool filled, ok; };\nstatic vector<DirectSlot> direct45;\nstatic uint64_t dm;\nbool check45(const X& p) {\n  uint64_t k=pp(p.a[0]^p.a[1]*0xcb24d0a5c88c35b3ULL^\n              p.a[2]*0x987be4be93102037ULL^p.a[3]*0x57728e5f8b0a2f1dULL);\n  DirectSlot &s=direct45[k & (direct45.size()-1)];\n  if(s.filled && equal(p.a,p.a+4,s.a))return s.ok;\n  bool yes=solv(p,26,0);\n  ++dm;\n  copy(p.a,p.a+4,s.a);s.filled=true;s.ok=yes;\n  return yes;\n}\n// Among the two new banks, C at e1+e2, D at e1-e2.\n// For c in C forbid d=-a-c from any a in A, and d=b+c from any b in B.\nstatic X forbidD45[243];\nstatic int selectC45[26],liveC45[26],liveD45[26];\nbool joint45(X p,X q,int k,int j) {\n  if(!k) {\n    if(!solv(q,26,0))return false;\n    copy_n(selectC45,26,liveC45);copy_n(sel,26,liveD45);return true;\n  }\n  if(pop(p)<k||pop(q)<26)return false;\n  int I[243],U[243],n=cu(p,I,U);\n  for(int h=n-1;h>=0&&U[h]>=k;h--){\n    int i=I[h];p.a[i>>6]^=1ULL<<(i&63);\n    X p2=band(p,EG[i]),q2=cut(q,forbidD45[i]);\n    for(int l=0;l<j;l++){int t=NE[SUM[i][selectC45[l]]];p2.a[t>>6]&=~(1ULL<<(t&63));}\n    selectC45[j]=i;\n    if(joint45(p2,q2,k-1,j+1))return true;\n  }\n  return false;\n}\n\nstatic bool fastMode45=true;\nstatic uint64_t quickDrops45=0;\nextern \"C\" void setFast45(bool value){fastMode45=value;}\n// Partition successively into actual pair/triple conflict sets.\n// The number of groups plus all unprocessed points is always a cap upper bound.\nbool quickNo45(X p,int upper){\n  while(nz(p)){\n    int u=popfirst(p);\n    X r=cut(p,EG[u]); // actual non-adjacent choices on a forbidden direction\n    if(!nz(r))continue;\n    int v=popfirst(r);\n    p.a[v>>6]&=~(1ULL<<(v&63));\n    if(--upper<26)return true;\n    int w=NE[SUM[u][v]];\n    uint64_t bit=1ULL<<(w&63);\n    if((p.a[w>>6]&bit) && !(EG[u].a[w>>6]&bit) && !(EG[v].a[w>>6]&bit)){\n      p.a[w>>6]&=~bit;\n      if(--upper<26)return true;\n    }\n  }\n  return false;\n}\nbool one45(const X& p,int size){\n  if(fastMode45 && quickNo45(p,size)){++quickDrops45;return false;}\n  return check45(p);\n}\nextern \"C\" void double45exact(const int*L,int n,const int*Y,int m,int offset,\n                                uint64_t*out,int *W) {\n  direct45.assign(1<<20,{});dm=0;quickDrops45=0;\n  for(int i=0;i<7;i++)out[i]=0;\n  for(int j=0;j<m;j++){\n    X bup[243]{},bdn[243]{};\n    for(int u=0;u<243;u++)for(int z=0;z<26;z++){\n      int v=Y[26*j+z];merge(bup[u],ct(SUM[u][v]));merge(bdn[u],ct(DIF[u][v]));\n    }\n    for(int i=0;i<n;i++){\n      X p=FID,q=FID;\n      for(int z=0;z<26;z++){\n        const int u=L[26*i+z];p=cut(p,bup[u]);q=cut(q,bdn[u]);\n      }\n      int x=pop(p),y=pop(q);\n      if(x<26||y<26)continue;\n      ++out[0];\n      bool ind=x<=y?(one45(p,x)&&one45(q,y)):(one45(q,y)&&one45(p,x));\n      if(!ind)continue; ++out[1];\n      for(int u=0;u<243;u++){\n        forbidD45[u]=X{};\n        for(int z=0;z<26;z++){\n          merge(forbidD45[u],ct(NE[SUM[u][L[26*i+z]]]));\n          merge(forbidD45[u],ct(SUM[u][Y[26*j+z]]));\n        }\n      }\n      if(!joint45(p,q,26,0))continue;\n      ++out[2];out[3]=i;out[4]=j+offset;out[5]=dm;out[6]=quickDrops45;\n      copy_n(liveC45,26,W);copy_n(liveD45,26,W+26);return;\n    }\n    if((j+1)%1000==0){\n      printf(\"N123 class19 double45 physical progress %d %d %llu %llu %llu\\n\",offset,offset+j+1,\n       (unsigned long long)out[0],(unsigned long long)out[1],(unsigned long long)dm);\n      fflush(stdout);\n    }\n  }\n  out[5]=dm;out[6]=quickDrops45;\n}\n"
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
B0=[(ia(B),len(B)) for B in sorted(B9|sol)]
base_a=ia(i for row in ADD for i in row);base_n=ia(NEG);base_e=ua(v for x in E for v in pk(x,2))
def all46(A,tot=27):
 lib.setTotal(tot)
 lib.prep(base_a,base_n,base_e,ia(A),len(A),0,voidu,voidi,0,voidu)
 lib.reset();ct=Counter()
 for B,k in B0:
  assert not lib.test(B,k,U9)
  for name,v in zip(('nodes','C ready','skip0','D leaves','skip1'),U9):ct[name]+=v
 n=lib.length();assert n==ct['D leaves']
 d=lib.data()
 P=sorted({tuple(bits(sum(d[i+j]<<(64*j) for j in range(4)))) for i in range(0,4*n,4)})
 for L in P:
  assert len(L)==tot and max(Counter(q%3 for q in L).values())<=10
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
 assert len(Z)==len(F)
 return L,len(st)

V5=tuple(v+(i,) for v in V for i in range(3));I5={v:i for i,v in enumerate(V5)}
S5=ia(I5[plus(a,b)] for a in V5 for b in V5);D5=ia(I5[plus(a,b,-1)] for a in V5 for b in V5);N5=ia(I5[neg(a)] for a in V5)
def paired(A,F,F2,targets,num,tag):
 K={norm(a+(0,)) for a in J}|{norm(V[a]+(1,)) for a in A}
 E5=[sum(1<<j for j,b in enumerate(V5) if a!=b and norm(plus(a,b,-1)) not in K) for a in V5]
 lib.mprep(S5,D5,N5,ua(v for x in E5 for v in pk(x,4)))
 L,ns=left_orbits(A,F)
 print('N126 absolute left orbits',num,tag,len(F),len(L),ns,flush=True)
 z=ua([0]*8);lib.mverify(ia(x for w in L for x in w),len(L),len(L[0]),ia(x for w in F2 for x in w),len(F2),len(F2[0]),ia(x for w in targets for x in w),len(targets),z)
 print('N126 H46 exact join',num,tag,len(L),len(F2),list(z),flush=True)
 if z[2]:
  print("N126 exact independent first hole witness",num,tag,L[z[3]],F2[z[4]],targets[z[7]],flush=True)
 return list(z)
EXP={2:2,4:2,5:2,19:512,20:512,21:22,23:2,24:512,26:30,27:30,33:22}
assert [A for A,w in OO]==[(0,1,3,4,11,14,15,16,26,53),(0,1,3,4,11,14,15,16,26,62),(0,1,3,4,11,14,15,16,53,62),(0,1,3,4,11,14,15,26,33,53),(0,1,3,4,11,14,15,26,33,62),(0,1,3,4,11,14,15,26,33,71),(0,1,3,4,11,14,15,26,53,62),(0,1,3,4,11,14,15,26,53,71),(0,1,3,4,11,14,15,33,53,62),(0,1,3,4,11,14,15,33,53,71),(0,1,3,4,11,14,26,33,34,53),(0,1,3,4,11,14,26,33,34,62),(0,1,3,4,11,14,26,33,34,71),(0,1,3,4,11,14,26,33,53,62),(0,1,3,4,11,14,26,33,53,71),(0,1,3,4,11,14,33,34,53,62),(0,1,3,4,11,14,33,34,53,71),(0,1,3,4,11,15,26,29,53,62),(0,1,3,4,11,15,26,29,53,71),(0,1,3,4,11,17,23,30,31,53),(0,1,3,4,11,17,30,31,53,56),(0,1,3,4,11,23,30,31,54,55),(0,1,3,4,11,26,29,33,34,53),(0,1,3,4,11,26,29,33,34,62),(0,1,3,4,11,29,30,31,53,56),(0,1,3,4,11,30,31,33,34,53),(0,1,3,4,17,35,56,59,60,61),(0,1,3,4,17,35,56,59,60,71),(0,1,3,11,14,15,26,33,36,53),(0,1,3,11,14,15,26,33,36,62),(0,1,3,11,14,15,26,33,53,62),(0,1,3,11,14,15,26,33,53,71),(0,1,3,11,16,26,34,36,53,71),(0,1,11,14,21,22,38,50,56,68)]
PROVED=[3,5,12,19,21,26,28,32]
inds=tuple(map(int,sys.argv[2:3])) or tuple(PROVED)
assert len(set(inds))==len(inds) and set(inds)<=set(PROVED)


# CLI: --memfd 19 runs the entire double45 branch in six disjoint workers.
assert inds==(19,),inds
A=OO[19][0]
H,meta=all46(A,26)
assert len(H)==129172
L,ns=left_orbits(A,H)
assert len(L)==17893 and ns==4
K={norm(a+(0,)) for a in J}|{norm(V[a]+(1,)) for a in A}
E5=[sum(1<<j for j,b in enumerate(V5) if a!=b and norm(plus(a,b,-1)) not in K) for a in V5]
lib.mprep(S5,D5,N5,ua(v for x in E5 for v in pk(x,4)))
lib.double45exact.argtypes=[ctypes.POINTER(ctypes.c_int),ctypes.c_int,ctypes.POINTER(ctypes.c_int),ctypes.c_int,
 ctypes.c_int,ctypes.POINTER(ctypes.c_uint64),ctypes.POINTER(ctypes.c_int)]
lib.double45exact.restype=None
P=ia(x for w in L for x in w)
print('N123 class19 double45 physical covered charts',len(L),len(H),ns,meta,flush=True)
if len(sys.argv)>3 and sys.argv[3]=="bench":
 import time
 assert len(sys.argv)==6
 lo,hi=map(int,sys.argv[4:6]);assert 0<=lo<hi<=len(H)
 Y=H[lo:hi];Q=ia(x for w in Y for x in w)
 vals=[]
 for fast in (False,True):
  lib.setFast45.argtypes=[ctypes.c_bool];lib.setFast45.restype=None;lib.setFast45(fast)
  O=ua([0]*7);W=ia([0]*52);start=time.monotonic()
  lib.double45exact(P,len(L),Q,len(Y),lo,O,W)
  vals.append(tuple(O[:3]));print("N123 physical double45 benchmark",fast,lo,hi,list(O),round(time.monotonic()-start,3),flush=True)
 assert vals[0]==vals[1] and not vals[0][2]
 sys.exit(0)
resume=(len(sys.argv)==4 and sys.argv[3]=="resume")
assert len(sys.argv)==3 or resume
prefix=[[0,3000],[21528,39528],[43057,46057],[64586,67586],[86114,89114],[107643,125643]]
tails_to_test=[[3000,7000],[7000,11000],[11000,15000],[15000,19000],[19000,21528],[39528,43057],[46057,50057],[50057,54057],[54057,58057],[58057,62057],[62057,64586],[67586,71586],[71586,75586],[75586,79586],[79586,83586],[83586,86114],[89114,93114],[93114,97114],[97114,101114],[101114,105114],[105114,107643],[125643,129172]]
if resume:
 segments=tails_to_test
 guard=bytearray(len(H))
 for a,b in prefix+segments:
  assert 0<=a<b<=len(H) and not any(guard[a:b])
  guard[a:b]=b"\x01"*(b-a)
 assert all(guard)
else:
 segments=[(a,min(a+4000,len(H))) for a in range(0,len(H),4000)]
print("N123 class19 double45 continuation schedule",resume,len(segments),segments,flush=True)
def worker(i,lo,hi):
 Y=H[lo:hi]
 O=ua([0]*7);W=ia([0]*52)
 lib.double45exact(P,len(L),ia(x for w in Y for x in w),len(Y),lo,O,W)
 print("N123 exact class19 double45 physical tail",i,lo,hi,len(L),list(O),flush=True)
 if O[2]:
  C=set(norm(p+(0,0)) for p in K)
  for bank,where in zip((L[O[3]],H[O[4]],list(W[:26]),list(W[26:])),((1,0),(0,1),(1,1),(1,2))):
   assert len(set(bank))==26
   C|={norm(V5[t]+where) for t in bank}
  assert len(C)==123
  assert not any(norm(plus(x,y,s)) in C for x,y in combinations(sorted(C),2) for s in (1,2))
  print("N123 scalar-checked fully compatible 123 fixture",i,L[O[3]],H[O[4]],list(W),flush=True)
 os._exit(2 if O[2] else 0)
active=set();codes=[]
for i,(lo,hi) in enumerate(segments):
 if len(active)>=8:
  q,status=os.waitpid(-1,0);assert q in active
  active.remove(q);codes.append(status)
 if (p0:=os.fork())==0:worker(i,lo,hi)
 active.add(p0)
while active:
 q,status=os.waitpid(-1,0);assert q in active
 active.remove(q);codes.append(status)
assert len(codes)==len(segments) and all(x==0 for x in codes),codes
print("N123 exact class19 double45 tail coverage terminal",len(H),len(segments),sum(b-a for a,b in segments),codes,flush=True)
