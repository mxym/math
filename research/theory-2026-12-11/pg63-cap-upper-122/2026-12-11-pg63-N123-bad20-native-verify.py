#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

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

from math import comb
src=[
("G6", "10000111012021201210 01000110110212021201 00100101101122001122 00010011100000111111 00001000011111111111"),
("G4", "10000111012021201211 01000110110212021202 00100101101122001120 00010011100000111112 00001000011111111111"),
("G5", "10000111012021201100 01000110110212021010 00100101101122001222 00010011100000111112 00001000011111111111"),
("G7", "10000111012021202212 01000110110212022122 00100101101122001002 00010011100000111222 00001000011111111111"),
("G3", "10000111012021110100 01000110110212101010 00100101101122122112 00010011100000111222 00001000011111111111"),
("G8", "10000111012022011100 01000110110210210210 00100101101120012012 00010011100001111222 00001000011111111111"),
("G2", "10000111211201012112 01000110110112010201 00100101101100221122 00010011100011112222 00001000011111111111"),
]
V=list(product(range(3),repeat=4));N=len(V);IX={v:i for i,v in enumerate(V)}
FULL=(1<<N)-1; P5=projective(list(product(range(3),repeat=5)))
S=[[IX[add(a,b)] for b in V] for a in V]
D=[[IX[add(a,b,-1)] for b in V] for a in V]
T=[[1<<IX[scale(2,add(a,b))] for b in V] for a in V]
NEG=[IX[scale(2,a)] for a in V]
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1
def tails(label,coords,tot=28):
 K=[norm(tuple(map(int,col))) for col in zip(*coords.split())]
 assert len(K)==20 and cap(K)
 D0=Counter(sum(dot(p,a)==0 for a in K) for p in P5)
 m=max(D0);assert m in (9,10)
 p=next(p for p in P5 if sum(dot(p,a)==0 for a in K)==m)
 k=next(i for i,c in enumerate(p) if c)
 strip=lambda a:a[:k]+a[k+1:]
 J={norm(strip(a)) for a in K if not dot(p,a)}
 A=sorted(IX[strip(scale(dot(p,a),a))] for a in K if dot(p,a))
 assert len(J)==m and len(A)==20-m
 E=[sum(1<<j for j,b in enumerate(V) if a!=b and norm(add(a,b,-1)) not in J) for a in V]
 def coloring(P):
  U=[];C=[];c=0
  while P:
   c+=1;S=P
   while S:
    b=S&-S;i=b.bit_length()-1;P^=b;S&=~(b|E[i])
    U.append(i);C.append(c)
  return U,C
 def aps(P,L,k,cb):
  if not k:cb(L);return
  if P.bit_count()<k:return
  U,C=coloring(P)
  for z,j in zip(reversed(U),reversed(C)):
   if j<k:return
   P^=1<<z;ban=0
   for x in L:ban|=T[x][z]
   aps(P&E[z]&~ban,L+[z],k-1,cb)
 B={j:set() for j in range((tot+2)//3,21-m)}
 def out(l):
  c=min(tuple(sorted(D[x][a] for x in l)) for a in l)
  B[len(l)].add(c)
 for b in B:aps(E[0],[0],b-1,out)
 print(label,'J',m,'solids',sorted(D0.items()),'B types',[(x,len(z)) for x,z in B.items()],flush=True)
 F={};stats=Counter()
 for size,BB in B.items():
  for L in BB:
   P=FULL;Q=FULL
   for a in A:
    for b in L:P&=~(1<<S[a][b]);Q&=~(1<<D[a][b])
   Bcomp=[sum(1<<y for y in {NEG[S[a][u]] for a in A}|{S[b][u] for b in L}) for u in range(81)]
   for Cn in range((tot+1-size)//2,min(tot-size,size)+1):
    Dn=tot-size-Cn
    assert 0<=Dn<=Cn<=size
    def Cgot(C):
     stats['C app '+str((size,Cn,Dn))]+=1
     J=Q
     for x in C:J&=~Bcomp[x]
     if J.bit_count()<Dn:return
     stats['D domain '+str((size,Cn,Dn))]+=1
     def Dgot(D0):
      stats['D cap '+str((size,Cn,Dn))]+=1
      U=tuple(sorted([4*x for x in L]+[4*x+1 for x in C]+[4*NEG[x]+2 for x in D0]))
      F[U]=1
     aps(J,[],Dn,Dgot)
    def shared(P0,Q0,L0,k):
     if Q0.bit_count()<Dn or P0.bit_count()<k:return
     if not k:Cgot(L0);return
     U,R=coloring(P0)
     for u,c in zip(reversed(U),reversed(R)):
      if c<k:return
      P0^=1<<u
      d=Q0&~Bcomp[u]
      if d.bit_count()<Dn:continue
      t=0
      for z in L0:t|=T[u][z]
      shared(P0&E[u]&~t,d,L0+[u],k-1)
    shared(P,Q,[],Cn)
 print(label,'H'+str(20+tot)+' normalized',len(F),'stats',dict(stats),flush=True)
 return J,A,sorted(F)

CPP="\n#include <bits/stdc++.h>\nusing namespace std;\nusing U=__uint128_t;\nstruct M{ uint64_t a[4]; M operator|(const M &r)const{return M{{a[0]|r.a[0],a[1]|r.a[1],a[2]|r.a[2],a[3]|r.a[3]}};} bool sub(const M &r)const{return !((a[0]&~r.a[0])|(a[1]&~r.a[1])|(a[2]&~r.a[2])|(a[3]&~r.a[3]));}\n inline int inter(const M &r)const {return __builtin_popcountll(a[0]&r.a[0])+__builtin_popcountll(a[1]&r.a[1])+__builtin_popcountll(a[2]&r.a[2])+__builtin_popcountll(a[3]&r.a[3]);}};\ninline M ct(int i){M t{};t.a[i>>6]=1ULL<<(i&63);return t;}\ninline int pc(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}\ninline U bt(int i){return U(1)<<i;}\ninline int tz(U x){return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}\ninline U wide(const uint64_t*p){return (U(p[1])<<64)|p[0];}\nconst U FULL=(U(1)<<81)-1;\nU E[81],TH[81][81],ban[81];\nint A[12],B[12],ADD[81][81],NEG[81],C[13],D[13],Hidx[500],Hn,Sq[11500],NS,NH,NA;\nM SS[11500],HH[500],W;\nvector<M> rows;\nuint64_t nodes,near0,skip0,leafs,skip1;\nint color(U p,int *I,int *R){int k=0,n=0;while(p){k++;U q=p;while(q){int j=tz(q);p^=bt(j);q&=~(bt(j)|E[j]);I[n]=j;R[n++]=k;}}return n;}\nbool dtry(U p,int k,int l,M w,M curr,int *keep,int nr){\n if(!k){\n  leafs++;\n  for(int i=0;i<nr;i++)if(curr.sub(HH[keep[i]])){skip1++;return false;}\n  for(int j=0;j<NS;j++)if(curr.inter(SS[j])>Sq[j])return false;\n  rows.push_back(curr);return false;\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i];\n  for(int j=0;j<l;j++)q&=~TH[i][D[j]];\n  D[l]=i;\n  if(dtry(q,k-1,l+1,w,curr|ct(3*NEG[i]+2),keep,nr))return true;\n }\n return false;\n}\nbool ctry(U p,U d,int k,int l,int t,M w){\n nodes++;\n if(pc(d)<t)return false;\n if(!k){\n  near0++;int ka[500],nr=0;\n  M w2=w;\n  for(U x=d;x;x&=x-1)w2=w2|ct(3*NEG[tz(x)]+2);\n  for(int j=0;j<Hn;j++)if(w.sub(HH[Hidx[j]])){\n   if(w2.sub(HH[Hidx[j]])){skip0++;return false;}\n   ka[nr++]=Hidx[j];\n  }\n  return dtry(d,t,0,w,w,ka,nr);\n }\n if(pc(p)<k)return false;\n int I[81],R[81],n=color(p,I,R);\n for(int z=n-1;z>=0&&R[z]>=k;z--){\n  int i=I[z];p^=bt(i);U q=p&E[i],zz=d&~ban[i];\n  if(pc(zz)<t)continue;\n  for(int j=0;j<l;j++)q&=~TH[i][C[j]];\n  C[l]=i;\n  if(ctry(q,zz,k-1,l+1,t,w|ct(3*i+1)))return true;\n }\n return false;\n}\nextern \"C\" void prep(const int*a,const int*z,const uint64_t*e,const int*b,int na,int ns,const uint64_t*m,const int*q,int nh,const uint64_t*h){\n NS=ns;NH=nh;NA=na;\n for(int i=0;i<NS;i++){Sq[i]=q[i];for(int j=0;j<4;j++)SS[i].a[j]=m[4*i+j];}\n for(int i=0;i<NH;i++)for(int j=0;j<4;j++)HH[i].a[j]=h[4*i+j];\n for(int i=0;i<NA;i++)A[i]=b[i];\n for(int i=0;i<81;i++)NEG[i]=z[i];\n for(int i=0;i<81;i++){\n  E[i]=wide(e+2*i);\n  for(int j=0;j<81;j++){\n   ADD[i][j]=a[i*81+j];TH[i][j]=bt(NEG[ADD[i][j]]);\n  }\n }\n}\nextern \"C\" bool test(const int*b,int r,uint64_t* out){\n U p=FULL,d=FULL;M w{};\n for(int j=0;j<r;j++){B[j]=b[j];w=w|ct(3*b[j]);}\n Hn=0;\n for(int j=0;j<NH;j++)if(w.sub(HH[j]))Hidx[Hn++]=j;\n for(int i=0;i<NA;i++)for(int j=0;j<r;j++){p&=~bt(ADD[A[i]][B[j]]);d&=~bt(ADD[A[i]][NEG[B[j]]]);}\n for(int c=0;c<81;c++){\n  U s=0;for(int i=0;i<NA;i++)s|=bt(NEG[ADD[A[i]][c]]);\n  for(int j=0;j<r;j++)s|=bt(ADD[B[j]][c]);\n  ban[c]=s;\n }\n nodes=near0=skip0=leafs=skip1=0;\n bool bad=false;\n for(int s=(28-r)/2;s<=min(r,27-r);s++){\n  if(ctry(p,d,s,0,27-r-s,w)){bad=true;break;}\n }\n out[0]=nodes;out[1]=near0;out[2]=skip0;out[3]=leafs;out[4]=skip1;\n if(bad)for(int j=0;j<4;j++)out[5+j]=W.a[j];\n return bad;\n}\n\nextern \"C\" void reset(){rows.clear();}\nextern \"C\" uint64_t length(){return rows.size();}\nextern \"C\" const uint64_t *data(){return rows.empty()?nullptr:rows[0].a;}\n\nusing X=M;\nX EG[243],FID{{~0ULL,~0ULL,~0ULL,(1ULL<<51)-1}};\nint SUM[243][243],DIF[243][243],NE[243];\ninline X band(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=y.a[i];return x;}\ninline X cut(X x,const X&y){for(int i=0;i<4;i++)x.a[i]&=~y.a[i];return x;}\ninline void merge(X&x,const X&y){for(int i=0;i<4;i++)x.a[i]|=y.a[i];}\ninline int pop(X x){return x.inter(FID);}\ninline bool nz(const X&x){return x.a[0]|x.a[1]|x.a[2]|x.a[3];}\ninline int popfirst(X &x){\n for(int i=0;i<4;i++)if(x.a[i]){int j=__builtin_ctzll(x.a[i]);x.a[i]&=x.a[i]-1;return 64*i+j;}abort();\n}\nint cu(X p,int*I,int*U){\n int n=0,k=0;\n while(nz(p)){k++;X r=p;while(nz(r)){int i=popfirst(r);p.a[i>>6]^=1ULL<<(i&63);r=cut(r,EG[i]);I[n]=i;U[n++]=k;}}\n return n;\n}\nint sel[32];\nbool solv(X p,int k,int j){\n if(!k)return true;\n if(pop(p)<k)return false;\n int I[243],U[243],n=cu(p,I,U);\n for(int h=n-1;h>=0&&U[h]>=k;h--){\n  int i=I[h];p.a[i>>6]^=1ULL<<(i&63);\n  X q=band(p,EG[i]);\n  for(int l=0;l<j;l++){int a=NE[SUM[sel[l]][i]];q.a[a>>6]&=~(1ULL<<(a&63));}\n  sel[j]=i;\n  if(solv(q,k-1,j+1))return true;\n }\n return false;\n}\nstruct Key {X a;int k; bool operator==(const Key&b)const{return k==b.k&&equal(a.a,a.a+4,b.a.a);}};\nuint64_t pp(uint64_t v){v=(v^(v>>30))*0xbf58476d1ce4e5b9UL;v=(v^(v>>27))*0x94d049bb133111ebUL;return v^(v>>31);}\nstruct Hash {size_t operator()(const Key&a)const{\n return pp(a.a.a[0]+3*a.k)^pp(a.a.a[1]+23*a.k)^pp(a.a.a[2]+13*a.k)^pp(a.a.a[3]+5*a.k);\n}};\nunordered_map<Key,bool,Hash> memo;\nuint64_t solved;\nbool testcap(const X&p,int n){\n if(pop(p)<n)return false;\n Key k{p,n};auto j=memo.find(k);if(j!=memo.end())return j->second;\n solved++; bool ok=solv(p,n,0); if(memo.size()<1000000)memo.emplace(k,ok);return ok;\n}\nextern \"C\" void mprep(const int *s,const int*d,const int*n,const uint64_t*e){\n for(int i=0;i<243;i++){\n  NE[i]=n[i];for(int j=0;j<4;j++)EG[i].a[j]=e[4*i+j];\n  for(int j=0;j<243;j++){SUM[i][j]=s[243*i+j];DIF[i][j]=d[243*i+j];}\n }\n}\nextern \"C\" void mverify(const int*L,int n,int p,const int*R,int m,int q,const int*T,int N,uint64_t*out){\n memo.clear();solved=0;\n for(int i=0;i<8;i++)out[i]=0;\n for(int j=0;j<m;j++){\n  X bup[243]{},bdn[243]{};\n  for(int u=0;u<243;u++)for(int z=0;z<q;z++){\n   int v=R[q*j+z];merge(bup[u],ct(SUM[u][v]));merge(bdn[u],ct(DIF[u][v]));\n  }\n  for(int i=0;i<n;i++){\n   X a=FID,b=FID;\n   for(int z=0;z<p;z++){\n    int u=L[p*i+z];a=cut(a,bup[u]);b=cut(b,bdn[u]);\n   }\n   int x=pop(a),y=pop(b);bool raw=false;\n   for(int h=0;h<N;h++){\n    int s=T[2*h],t=T[2*h+1];\n    if(x<s||y<t)continue;\n    raw=true;\n    if((x-s<=y-t)?(testcap(a,s)&&testcap(b,t)):(testcap(b,t)&&testcap(a,s))){\n      out[2]++;\n      if(out[2]==1){out[3]=i;out[4]=j;out[5]=x;out[6]=y;out[7]=h;}\n      break;\n    }\n   }\n   out[0]+=raw;\n  }\n }\n out[1]=solved;\n}\n"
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


V5=list(product(range(3),repeat=5));I5={v:i for i,v in enumerate(V5)}
S5=ia(I5[add(a,b)] for a in V5 for b in V5);D5=ia(I5[add(a,b,-1)] for a in V5 for b in V5);N5=ia(I5[scale(2,a)] for a in V5)
from sys import argv
label0=argv[2]
assert label0 in {t for t,s in src}
for label,coords in src:
 if label!=label0:continue
 X=[norm(tuple(map(int,col))) for col in zip(*coords.split())]
 q=max(P5,key=lambda p:sum(dot(p,a)==0 for a in X))
 j=next(i for i,c in enumerate(q) if c)
 K={norm(a[:j]+a[j+1:]+(dot(a,q),)) for a in X}
 E5=[sum(1<<j for j,y in enumerate(V5) if a!=y and norm(add(a,y,-1)) not in K) for a in V5]
 lib.mprep(S5,D5,N5,ua(v for x in E5 for v in pk(x,4)))
 decode=lambda r:I5[V[r>>2]+(r&3,)]
 def run(F,G,W,tag):
  if not F or not G:return
  z=ua([0]*8)
  lib.mverify(ia(decode(r) for a in F for r in a),len(F),len(F[0]),ia(decode(r) for a in G for r in a),len(G),len(G[0]),ia(x for w in W for x in w),len(W),z)
  print('N123 bad20 actual',label,tag,len(F),len(G),list(z),flush=True)
  if z[2]:
   print('N123 bad20 actual independent pair',label,tag,F[z[3]],G[z[4]],W[z[7]],flush=True)
   raise SystemExit(2)

 _,_,B=tails(label,coords,26)
 run(B,B,((25,26),(26,25)),'46/46')
 if label in ('G3','G6','G7'):break
 _,_,C=tails(label,coords,27)
 run(C,C,tuple((k,49-k) for k in range(22,28)),'47/47')
 run(C,B,((24,26),(25,25),(26,24)),'47/46')
 if label not in ('G2','G4'):break
 _,_,E=tails(label,coords,28)
 assert len(E)=={'G2':30,'G4':2}[label]
 run(E,E,tuple((k,47-k) for k in range(19,29)),'48/48')
 run(E,C,tuple((k,48-k) for k in range(21,28)),'48/47')
 run(E,B,((23,26),(24,25),(25,24),(26,23)),'48/46')
 _,_,F=tails(label,coords,25)
 run(E,F,((25,25),),'48/45')
 break
print('N123 bad20 physical complete',label0,flush=True)
