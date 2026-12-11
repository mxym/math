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


CPP="#include <bits/stdc++.h>\nusing namespace std;\nusing U=__uint128_t;\nstruct Cut { uint64_t w[4];int q; U d;};\nstruct W243{\n uint64_t b[4]={};\n void put(int i){b[i/64]|=uint64_t(1)<<(i%64);}\n};\ninline int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}\ninline int ctz(U x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}\ninline int pc(W243 x,const Cut &c){int t=0;for(int i=0;i<4;i++)t+=__builtin_popcountll(x.b[i]&c.w[i]);return t;}\ninline U bit(int i){return U(1)<<i;}\nstatic U E[81],TH[81][81],FULL=(U(1)<<81)-1;\nstatic int ADD[81][81],NEG[81],Csel[11],Dsel[10];\nstatic vector<array<int,10>> bases,ctuples; static vector<U> cbits;\nstatic int ca[10]; static U bans[81];\nstatic vector<Cut> cuts;\nstatic vector<pair<U,int>> dc;\nstatic uint64_t rawC,rawD,partD,terminalD,good,cnodes;\nstatic set<array<uint64_t,4>> actual;\nstatic int col[10][81],colNum[10][81];\nstatic int color(U p,int *I,int *K){int i=0,k=0;while(p){k++;U q=p;while(q){int j=ctz(q);p^=bit(j);q&=~(bit(j)|E[j]);I[i]=j;K[i++]=k;}}return i;}\nstatic void runD(U p,int k,int level,W243 w,U ds){\n if(k==0){\n  terminalD++;\n  good++;\n  actual.insert({w.b[0],w.b[1],w.b[2],w.b[3]});\n  return;\n }\n if(pc(p)<k)return;\n int I[81],K[81],n=color(p,I,K);\n for(int z=n-1;z>=0&&K[z]>=k;--z){\n  int i=I[z];p^=bit(i);U u=p&E[i];\n  for(int j=0;j<level;j++)u&=~TH[i][Dsel[j]];\n  U ns=ds|bit(i);bool no=false;\n  for(auto [x,c]:dc){if(x&bit(i)){int used=pc(ns&x);if(used>c){no=true;break;}if(used==c)u&=~x;}}\n  if(no)continue;\n  Dsel[level]=i; W243 v=w; v.put(3*NEG[i]+2);\n  runD(u,k-1,level+1,v,ns);\n }\n}\nstatic void cdone(U d,int want,W243 w){\n if(pc(d)<want)return;  rawD++;\n for(const Cut& cut:cuts){\n  int s=pc(w,cut);\n  if(s>cut.q)return;\n  if(s==cut.q){d&=~cut.d;if(pc(d)<want)return;}\n }\n dc.clear();\n for(const Cut& cut:cuts){int q=cut.q-pc(w,cut);U m=d&cut.d;if(q>=want||pc(m)<=q)continue;dc.emplace_back(m,q);}\n sort(dc.begin(),dc.end()); vector<pair<U,int>> unique; for(auto x:dc){if(!unique.empty()&&unique.back().first==x.first)continue;unique.push_back(x);}dc.swap(unique);\n partD++;runD(d,want,0,w,0);\n}\nstatic void runC(U p,U d,int k,int level,W243 w){\n cnodes++;\n if(k==0){cdone(d,9,w);return;}\n if(pc(p)<k||pc(d)<9)return;\n int I[81],K[81],n=color(p,I,K);\n for(int z=n-1;z>=0&&K[z]>=k;--z){\n  int i=I[z];p^=bit(i);U u=p&E[i],v=d&~bans[i];\n  if(pc(v)<9)continue;\n  for(int j=0;j<level;j++)u&=~TH[i][Csel[j]];\n  Csel[level]=i;W243 y=w;y.put(3*i+1);\n  runC(u,v,k-1,level+1,y);\n }\n}\nextern \"C\" void init(const int *add,const int *neg,const int *lo,const uint64_t *ep,int n,const int *B,int C,const int *T){\n for(int i=0;i<81;i++){\n  NEG[i]=neg[i];\n  for(int j=0;j<81;j++){\n   ADD[i][j]=add[i*81+j];TH[i][j]=bit(neg[ADD[i][j]]);\n  }\n  E[i]=(U(ep[i*2+1])<<64)|ep[i*2];\n }\n bases.clear();cbits.clear();ctuples.clear();\n for(int i=0;i<n;i++){array<int,10> b;copy(B+i*10,B+i*10+10,b.begin());bases.push_back(b);}\n for(int i=0;i<C;i++){array<int,10> c;copy(T+i*10,T+i*10+10,c.begin());ctuples.push_back(c);U x=0;for(int u:c)x|=bit(u);cbits.push_back(x);}\n}\nextern \"C\" void solve(const int *A,int n,const uint64_t *V,const int *Y,int general){\n copy(A,A+10,ca); cuts.clear();actual.clear();rawC=rawD=partD=terminalD=good=cnodes=0;\n for(int i=0;i<n;i++){\n  Cut c;copy(V+4*i,V+4*i+4,c.w);c.q=Y[i];c.d=0;\n  for(int j=0;j<81;j++){int k=3*NEG[j]+2;if(c.w[k/64]>>(k%64)&1)c.d|=bit(j);}\n  cuts.push_back(c);\n }\n int iB=0;\n for(auto &B:bases){\n  U cp=FULL,dp=FULL;\n  W243 w;\n  for(int b:B){\n   w.put(3*b);\n   for(int a:ca){cp&=~bit(ADD[a][b]);dp&=~bit(ADD[a][NEG[b]]);}\n  }\n  if(pc(dp)<8||pc(cp)<9)continue;\n  for(int c=0;c<81;c++){\n   U ban=0;for(int a:ca)ban|=bit(NEG[ADD[a][c]]);\n   for(int b:B)ban|=bit(ADD[b][c]);\n   bans[c]=ban;\n  }\n  if(!general&&pc(cp)>=10)for(size_t z=0;z<cbits.size();z++){\n   if(cbits[z]&~cp)continue;\n   rawC++;\n   U d=dp;W243 v=w;\n   for(int c:ctuples[z]){d&=~bans[c];v.put(3*c+1);}\n   cdone(d,8,v);\n  }\n  if(general)runC(cp,dp,9,0,w);\n  iB++;\n }\n cout<<\"native H46: \"<<rawC<<\" \"<<cnodes<<\" \"<<rawD<<\" \"<<partD<<\" \"<<terminalD<<\" \"<<good<<\" true masks \"<<actual.size()<<endl;\n if(actual.size()){\n  auto w=*actual.begin();cout<<\"first native H46\";\n  for(int i=0;i<243;i++)if(w[i/64]>>(i%64)&1)cout<<\" \"<<i;\n  cout<<endl;\n }\n}\nextern \"C\" int count(){return actual.size();}\nextern \"C\" void masks(uint64_t*out){for(auto w:actual)for(auto x:w)*out++=x;}\n\nextern \"C\" void stats(uint64_t*out){ const uint64_t a[]={rawC,cnodes,rawD,partD,terminalD,good,actual.size()};copy(a,a+7,out);}\n"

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
EXPECTED=[[0,432126,88022,71108,0,0,0],[0,435099,88373,66497,0,0,0],[0,433445,88270,70474,0,0,0],[0,461775,88264,74762,0,0,0],[0,419574,88257,71461,0,0,0],[0,450856,88922,71492,0,0,0],[0,423638,88356,77326,0,0,0],[0,428953,88363,68274,0,0,0],[0,447250,88954,74490,0,0,0],[0,435144,88649,75768,0,0,0],[0,449441,89932,79378,0,0,0],[0,419153,88258,69287,0,0,0],[0,522502,89095,71906,0,0,0],[0,408309,88356,75096,0,0,0],[0,405815,88560,72594,0,0,0],[0,401706,88244,73380,0,0,0],[0,394645,88674,74800,0,0,0],[0,419834,88641,72202,0,0,0],[0,410753,87732,81392,0,0,0],[0,444522,88332,80044,0,0,0],[0,445710,88697,66756,0,0,0],[0,428509,88392,72141,0,0,0],[0,442387,89010,68202,0,0,0],[0,430859,88372,63812,0,0,0],[0,456702,89424,77020,0,0,0],[0,496575,88704,51632,0,0,0],[0,441945,88868,62560,0,0,0],[0,481421,90742,77490,0,0,0],[0,497427,91008,77485,0,0,0],[0,498871,91791,73686,0,0,0],[0,543623,90836,77532,0,0,0],[0,513250,90980,78670,0,0,0],[0,509469,90949,76914,0,0,0],[0,491564,91698,73884,0,0,0],[0,546997,91556,75544,0,0,0],[0,520805,91290,73924,0,0,0],[0,510339,88618,80138,0,0,0],[0,487769,88511,76746,0,0,0],[0,496074,88460,76575,0,0,0],[0,494247,89072,75382,0,0,0],[0,515970,88623,77930,0,0,0],[0,498621,89197,75470,0,0,0],[0,494772,88739,75140,0,0,0],[0,536718,89499,76598,0,0,0],[0,503459,88543,77620,0,0,0],[0,505111,88639,74096,0,0,0],[0,541996,89360,74160,0,0,0],[0,524796,88624,81260,0,0,0],[0,506884,88930,76252,0,0,0],[0,505472,88452,75810,0,0,0],[0,507669,88524,74986,0,0,0],[0,491866,88259,77427,0,0,0],[0,502747,88724,73430,0,0,0],[0,517283,88600,69712,0,0,0],[0,518309,88697,70419,0,0,0],[0,515452,88461,77240,0,0,0],[0,520863,88353,76720,0,0,0],[0,518425,88539,69991,0,0,0],[0,577042,90539,76695,0,0,0],[0,576160,90377,74947,0,0,0],[0,671811,90304,79518,0,0,0],[0,520147,89861,70480,0,0,0],[0,631793,89508,72984,0,0,0],[0,523095,89907,69376,0,0,0],[0,521939,89965,69827,0,0,0],[0,486238,88438,69237,0,0,0],[0,556775,88462,68240,0,0,0],[0,495263,92942,73808,0,0,0]]
seen=0
def pk(v,k):
 return [(v>>(64*j))&u64 for j in range(k)]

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
 A=set();go(E[0],9,[0],1)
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
 print('J8 K18',Jidx,len(A),len(M),len(orbs),Counter(w for B,w in orbs),flush=True)
 print('J8 first K',orbs[:4],flush=True)


 # Catalog the exact physical translations of C10; A and B have been independently translated to contain 0.
 Ccatalog=sorted({tuple(sorted(ADD[u][i] for i in S0)) for S0 in A for u in range(N)})
 assert (len(A),len(M),len(orbs),len(Ccatalog))=={25:(528,48,19,42768),27:(792,384,8,64152),28:(1584,64,41,128304)}[Jidx[-1]]
 print('physical ten banks',len(Ccatalog),flush=True)
 lib.init(ia(i for row in ADD for i in row),ia(NEG),None,ua(w for p in E for w in pk(p,2)),len(A),ia(i for row in sorted(A) for i in row),len(Ccatalog),ia(i for row in Ccatalog for i in row))
 I5={v:i for i,v in enumerate(V5)};U5=projective(V5);IN={u:i for i,u in enumerate(U5)}
 cutH=[]
 for u in U5:
  W=[0]*3
  for i,x in enumerate(V5):W[dot(u,x)]|=1<<i
  cutH.append((u,W))
 cutS=[]
 for j,u in enumerate(U5):
  for i,v in enumerate(U5[j+1:],j+1):
   if i>=min(IN[norm(add(u,v))],IN[norm(add(u,v,-1))]):continue
   W=[0]*9
   for k,x in enumerate(V5):W[3*dot(u,x)+dot(v,x)]|=1<<k
   cutS.append((u,v,W))
 assert len(cutH)==121 and len(cutS)==1210
 for j0,(A0,w0) in enumerate(orbs):
  C0={v+(0,) for v in J}|{norm(V4[i]+(1,)) for i in A0}
  assert len(C0)==18 and cap(C0)
  hx=[(w,18-sum(dot(u,x)==0 for x in C0)) for u,W in cutH for w in W]
  sx=[(w,8-sum(not dot(u,x) and not dot(v,x) for x in C0)) for u,v,W in cutS for w in W]
  cut=sorted(hx+sx,key=lambda t:t[1])
  print('N130 native local K18',Jidx[-1],j0,A0,w0,flush=True)
  assert all(q>=0 for w,q in cut)
  lib.solve(ia(A0),len(cut),ua(z for w,q in cut for z in pk(w,4)),ia(q for w,q in cut),1)
  assert not lib.count()
  metrics=ua([0]*7)
  lib.stats(metrics)
  assert list(metrics)==EXPECTED[seen]
  seen+=1
assert seen==len(EXPECTED)==68
assert tuple(map(sum,zip(*EXPECTED)))==(0,33165759,6064298,5007197,0,0,0)
# Independent explicit positive control: relax only the bound on the 4-cuts to 19.
# K18 is still the genuine pencil member; all homogeneous solids remain at most8.
J={P[i] for i in J0[0]}
A0=(0,4,10,24,29,42,48,53,59,65)
W=(0,12,32,33,45,68,74,79,85,96,102,109,119,121,131,137,141,151,153,169,176,184,189,201,206,208,217,224)
control={norm(q+(0,0)) for q in J}|{norm(V4[i]+(1,0)) for i in A0}|{norm(V5[i]+(1,)) for i in W}
assert len(control)==46 and cap(control)
cuts=[{x for x in control if dot(u,x)==0} for u in P6]
assert max(map(len,cuts))==19 and max(len(A&B) for A,B in combinations(cuts,2))==8
assert tuple(sum(i%3==t for i in W) for t in range(3))==(10,9,9)
print('PASS h46 local exact: 68 charts, C9 nodes=33165759, raw D>=9=6064298, cut feasible domains=5007197, full leaves=0. Positive H46/4cut19 control.',flush=True)
