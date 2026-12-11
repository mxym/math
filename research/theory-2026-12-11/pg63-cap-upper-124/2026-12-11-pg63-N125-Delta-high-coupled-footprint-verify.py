#!/usr/bin/env python3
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
 C=set(combinations(range(36),r));L=[]
 while C:
  B=min(C);ORB={tuple(sorted(p[j] for j in B)) for p in mps}
  assert ORB<=C
  C-=ORB;L.append((B,len(ORB)))
 return L

from collections import defaultdict
from math import lcm
def masks(T,R,s):
 RR=set(R);M=Counter();c=0
 for W in T:
  U=sum(1<<j for i,j in W if i not in RR)
  if U.bit_count()>s:continue
  if U:M[U]+=1
  else:c+=1
 return c,M
def data(typ):
 X,A,U=model((0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1))
 P=defaultdict(list);Q=defaultdict(list)
 for i,a in enumerate(A):
  for j,b in enumerate(A):
   P[add(a,b)].append((i,j));Q[add(a,b,-1)].append((i,j))
 return [F for F in P.values() if len(F)>=2]+list(Q.values())
def linbound(c,M,s):
 ds=Counter()
 for U,m in M.items():
  ds.update({i:m*2520//U.bit_count() for i in bits(U)})
 return c+sum(sorted(ds.values(),reverse=True)[:s])//2520

def data2(typ):
 X,A,U=model((0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1))
 P=defaultdict(list);Q=defaultdict(list)
 for i,a in enumerate(A):
  for j,b in enumerate(A):
   P[add(a,b)].append((i,j));Q[add(a,b,-1)].append((i,j))
 return [F for F in P.values() if len(F)==2],[F for F in P.values() if len(F)>=4]+list(Q.values())
def closure(M,b):
 M=sorted(M,key=lambda U:(U.bit_count(),U));Uset={0}
 for x in M:
  Uset|={y for a in Uset if (y:=x|a).bit_count()<=b}
 return Uset
def exact(T,R,s,try2=True):
 U,V=data2(T);c,M=masks(V,R,s);c2,M2=masks(U,R,s)
 US=closure(M,s)
 q=max(c+sum(m for x,m in M.items() if x&~y==0) for y in US)
 if M2 and try2:
  Slist=list(set.union(*(set(bits(U)) for U in M2)))
  q2=max(c2+sum(m for x,m in M2.items() if x&~y==0) for Y in combinations(Slist,min(s,len(Slist))) for y in [sum(1<<i for i in Y)])
 else:q2=c2
 return q,q2,len(US),max(U.bit_count() for U in US)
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
 C=set(combinations(range(36),r));L=[]
 while C:
  B=min(C);ORB={tuple(sorted(p[j] for j in B)) for p in mps}
  assert ORB<=C
  C-=ORB;L.append((B,len(ORB)))
 return L

from collections import defaultdict
from math import lcm
def masks(T,R,s):
 RR=set(R);M=Counter();c=0
 for W in T:
  U=sum(1<<j for i,j in W if i not in RR)
  if U.bit_count()>s:continue
  if U:M[U]+=1
  else:c+=1
 return c,M
def data(typ):
 X,A,U=model((0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1))
 P=defaultdict(list);Q=defaultdict(list)
 for i,a in enumerate(A):
  for j,b in enumerate(A):
   P[add(a,b)].append((i,j));Q[add(a,b,-1)].append((i,j))
 return [F for F in P.values() if len(F)>=2]+list(Q.values())
def linbound(c,M,s):
 ds=Counter()
 for U,m in M.items():
  ds.update({i:m*2520//U.bit_count() for i in bits(U)})
 return c+sum(sorted(ds.values(),reverse=True)[:s])//2520

def data2(typ):
 X,A,U=model((0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1))
 P=defaultdict(list);Q=defaultdict(list)
 for i,a in enumerate(A):
  for j,b in enumerate(A):
   P[add(a,b)].append((i,j));Q[add(a,b,-1)].append((i,j))
 return [F for F in P.values() if len(F)==2],[F for F in P.values() if len(F)>=4]+list(Q.values())
def closure(M,b):
 M=sorted(M,key=lambda U:(U.bit_count(),U));Uset={0}
 for x in M:
  Uset|={y for a in Uset if (y:=x|a).bit_count()<=b}
 return Uset
def exact(T,R,s,try2=True):
 U,V=data2(T);c,M=masks(V,R,s);c2,M2=masks(U,R,s)
 US=closure(M,s)
 q=max(c+sum(m for x,m in M.items() if x&~y==0) for y in US)
 if M2 and try2:
  Slist=list(set.union(*(set(bits(U)) for U in M2)))
  q2=max(c2+sum(m for x,m in M2.items() if x&~y==0) for Y in combinations(Slist,min(s,len(Slist))) for y in [sum(1<<i for i in Y)])
 else:q2=c2
 return q,q2,len(US),max(U.bit_count() for U in US)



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

CPP="\n#include <bits/stdc++.h>\nusing namespace std;\nusing U=uint64_t;\nstruct Q{U x[4]{};};\ninline bool b(const Q&m){return m.x[0]|m.x[1]|m.x[2]|m.x[3];}\ninline void turn(Q&m,int v){m.x[v>>6]^=1ULL<<(v&63);}\ninline int take(Q &m){for(int k=0;k<4;k++)if(m.x[k]){int p=__builtin_ctzll(m.x[k]);m.x[k]&=m.x[k]-1;return p+64*k;}abort();}\ninline int pop(U z){return __builtin_popcountll(z);}\ninline int inter(const Q&a,const Q&c){int n=0;for(int k=0;k<4;k++)n+=pop(a.x[k]&c.x[k]);return n;}\nQ FF[243];\nU posr[243],negr[243],R,Lmask;\nU edgeends[40], edgereq[40];\nint a[36][36],w[36],L[36],NRL,G[36],NRG;\nint Wc,C0,UP,nn,budget,mid,np,wpc,POS_FLOOR;\nU pM[243];int pW[243];\nU aM[486];int aW[486];\nstruct row {U S;int x,y;};\nvector<row> tails;\nU sums[60][60];\nuint64_t seen,total,hits,upper,climb;\n\nint bound(Q m){\n int n=0;\n while(b(m)){\n  Q q=m;int best=-1,k=-1;\n  while(b(q)){int j=take(q),z=inter(m,FF[j]);if(z>k){k=z;best=j;}}\n  turn(m,best);Q u;\n  for(int i=0;i<4;i++)u.x[i]=m.x[i]&FF[best].x[i];\n  n++;\n  while(b(u)){int j=take(u);turn(m,j);for(int i=0;i<4;i++)u.x[i]&=FF[j].x[i];}\n }\n return n;\n}\nextern \"C\" void ckprep(const U *fb){\n for(int j=0;j<243;j++)for(int i=0;i<4;i++)FF[j].x[i]=fb[4*j+i];\n}\nvoid verify(U S,int z,int lose){\n if(z<13+lose)return;\n hits++;upper=max(upper,(U)z);\n Q p0,p1;\n for(int i=0;i<243;i++){\n  if(!(posr[i]&~S))turn(p0,i);\n  if(!(negr[i]&~S))turn(p1,i);\n }\n int q0=bound(p0),q1=bound(p1);assert(q0>=0&&q1>=0&&q0<60&&q1<60);\n sums[q0][q1]++;\n if(q0+q1>=mid)tails.push_back({S,q0,q1});\n}\nvoid wide(U S,U Z,int start,int k,int z,int ng,const U*M,const int*V,int lose){\n if(!k){\n  total++;\n  for(int i=0;i<ng;i++)if(!(M[i]&~S))z+=V[i];\n  verify(Z|S,z-pop(R&S),lose);return;\n }\n for(int i=start;i<=NRG-k;i++)wide(S|(1ULL<<G[i]),Z,i+1,k-1,z,ng,M,V,lose);\n}\n\nint third[243][243], picked[243], ncaps, pcaps;\nuint64_t NODES,EXCT,CALLS,SOL;\nint targets[2];\nQ HN;\nU solvedMask=0;\nunordered_map<U, U> cacheN;\ninline int count(const Q&a){return pop(a.x[0])+pop(a.x[1])+pop(a.x[2])+pop(a.x[3]);}\ninline bool contains(const Q&a,int i){return a.x[i/64]>>(i%64)&1;}\ninline void erase(Q&a,int i){a.x[i/64]&=~(1ULL<<(i%64));}\ninline Q adj(Q P,int u){for(int j=0;j<4;j++)P.x[j]&=~FF[u].x[j];return P;}\nint color(Q P,int*L,int*C){\n int n=0,k=0;\n while(b(P)){\n  Q T=P;k++;\n  while(b(T)){\n   int j=take(T);erase(P,j);\n   for(int h=0;h<4;h++)T.x[h]&=FF[j].x[h];\n   L[n]=j;C[n++]=k;\n  }\n }\n return n;\n}\nbool goCap(Q P,int want,int depth,U G,int lim,bool pos);\nbool negative(U G,int lim){\n auto p=cacheN.find(G);\n if(p!=cacheN.end()){if(p->second==~0ULL)return false;solvedMask=p->second;return true;}\n bool val=goCap(HN,targets[1],0,G,lim,false);\n if(cacheN.size()<250000)cacheN[G]=val?solvedMask:~0ULL;\n return val;\n}\nbool goCap(Q P,int want,int depth,U G,int lim,bool pos){\n NODES++;\n if(!want){\n  if(!pos){solvedMask=G;return true;}\n  return negative(G,lim);\n }\n if(count(P)<want)return false;\n const U* req=pos?posr:negr;\n Q Q0=P;\n while(b(Q0)){\n  int j=take(Q0);\n  if(pop(G|req[j])>lim)erase(P,j);\n }\n if(count(P)<want)return false;\n int L[243],C[243];\n int n=color(P,L,C);\n while(n){\n  --n;if(C[n]<want)return false;\n  int j=L[n]; erase(P,j);Q S=adj(P,j);\n  int *row=picked+(pos?0:120);\n  for(int d=0;d<depth;d++)erase(S,third[j][row[d]]);\n  row[depth]=j;\n  if(goCap(S,want-1,depth+1,G|req[j],lim,pos))return true;\n }\n return false;\n}\nextern \"C\" void set_third(const int*t){for(int i=0;i<243;i++)copy(t+243*i,t+243*i+243,third[i]);}\nextern \"C\" U check_stats(int i){return i==0?NODES:i==1?EXCT:i==2?CALLS:SOL;}\n\nvoid chooseZ(U Z,int start,int k,int q,int left){\n if(!k){\n  if(q+UP<13)return;\n  U M[486];int V[486],n=0,s=0;\n  for(int i=0;i<nn;i++){\n   U v=aM[i];\n   if((v&Lmask)&~Z)continue;\n   U t=v&~Lmask;\n   if(pop(t)>left)continue;\n   M[n]=t;V[n++]=aW[i];s+=aW[i];\n  }\n  if(q+Wc+s<13)return;\n  int lose=0;U used=0;\n  for(int i=0;i<40;i++)if(!(edgeends[i]&used) && !(edgereq[i]&~Z)){used|=edgeends[i];lose++;}\n  if(q+Wc+s<13+lose)return;\n  if(POS_FLOOR>0){\n   int z=q+wpc;\n   for(int i=0;i<np;i++){\n    U v=pM[i];if(((v&Lmask)&~Z)||pop(v&~Lmask)>left)continue;\n    z+=pW[i];\n   }\n   if(z<POS_FLOOR+lose)return;\n  }\n  if(left>=2 && mid<60){\n   Q plus0,plusAll,minusAll;\n   int possExtra=0;\n   for(int j=0;j<243;j++){\n    U P=posr[j],N=negr[j];\n    if(!(P&~Z))turn(plus0,j);\n    if(!((P&Lmask)&~Z) && pop(P&~Lmask)<=left)turn(plusAll,j);\n    if(!((N&Lmask)&~Z) && pop(N&~Lmask)<=left)turn(minusAll,j);\n   }\n   for(int j=0;j<np;j++){\n    U v=pM[j];if((v&~Lmask) && !((v&Lmask)&~Z) && pop(v&~Lmask)<=left)possExtra+=pW[j];\n   }\n   int p=min({23,bound(plusAll),bound(plus0)+left+possExtra});\n   if(p+23<mid)return;\n   int m=min(23,bound(minusAll));\n   if(p+m<mid)return;\n  }\n  seen++;\n  if(mid==60){wide(0,Z,0,left,q+Wc,n,M,V,lose);return;}\n  Q HP;\n  HN=Q{};\n  for(int j=0;j<243;j++){\n    U P=posr[j],N=negr[j];\n    if(!((P&Lmask)&~Z) && pop(P&~Lmask)<=left)turn(HP,j);\n    if(!((N&Lmask)&~Z) && pop(N&~Lmask)<=left)turn(HN,j);\n  }\n  int a=min(23,bound(HP)),d=min(23,bound(HN));\n  if(a+d<mid)return;\n  EXCT++;\n  for(int z=mid-d;z<=a;z++){\n   CALLS++;targets[0]=z;targets[1]=mid-z;cacheN.clear();\n   if(!negative(Z,pop(Z)+left))continue;\n   if(goCap(HP,z,0,Z,pop(Z)+left,true)){\n    U Y=solvedMask;\n    for(int i=0;i<NRG && pop(Y)<pop(Z)+left;i++)Y|=1ULL<<G[i];\n    assert(pop(Y)==pop(Z)+left);\n    SOL++;tails.push_back({Y,z,mid-z});break;\n   }\n  }\n  return;\n }\n for(int i=start;i<=NRL-k;i++){\n  int u=L[i],g=w[u];U x=Z;\n  while(x){int v=__builtin_ctzll(x);x&=x-1;g+=a[u][v];}\n  if((R>>u)&1)g--;\n  chooseZ(Z|(1ULL<<u),i+1,k-1,q+g,left);\n }\n}\nextern \"C\" void searchR(int s,U rr,int wc,int c2,int up,int md,\n int nm,const U*wm,const int*wv,int nsm,const U*sm,const int*sv,int nmpos,int wcpos,const U*mpos,const int*wpos,int pr0,const U*p,const U*n,const U*ends,const U*reqs,U*out){\n assert(nm<=486);\n R=rr;Wc=wc;C0=c2;UP=up;mid=md;budget=s;nn=nm;Lmask=0;np=nmpos;wpc=wcpos;POS_FLOOR=pr0;\n assert(np<=243);for(int i=0;i<np;i++){pM[i]=mpos[i];pW[i]=wpos[i];}\n fill(&a[0][0],&a[0][0]+36*36,0);fill(w,w+36,0);\n for(int i=0;i<nm;i++){aM[i]=wm[i];aW[i]=wv[i];}\n for(int i=0;i<nsm;i++){\n  U z=sm[i];assert(z&&pop(z)<=2);Lmask|=z;\n  int q=__builtin_ctzll(z);z&=z-1;\n  if(z){int j=__builtin_ctzll(z);a[q][j]=a[j][q]=sv[i];}else w[q]=sv[i];\n }\n NRL=NRG=0;\n for(int i=0;i<36;i++)if((Lmask>>i)&1)L[NRL++]=i;else G[NRG++]=i;\n copy(p,p+243,posr);copy(n,n+243,negr);\n copy(ends,ends+40,edgeends);copy(reqs,reqs+40,edgereq);\n for(int j=0;j<40;j++)assert(!(edgereq[j]&~Lmask));\n tails.clear();cacheN.clear();seen=total=hits=upper=0;NODES=EXCT=CALLS=SOL=0;fill(&sums[0][0],&sums[0][0]+3600,0);\n for(int k=max(0,s-NRG);k<=min(s,NRL);k++)\n  chooseZ(0,0,k,C0,s-k);\n out[0]=seen;out[1]=total;out[2]=hits;out[3]=upper;out[4]=tails.size();\n}\nextern \"C\" U caprow(int i){return tails[i].S;}\nextern \"C\" U caphist(int i,int j){return sums[i][j];}\n"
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
from sys import argv
r,s=map(int,argv[2:4])
assert 0<=r<=6 and r<=s and r+s<=13
SAFE={0:40,1:41,2:42,3:43,4:44}
mps=maps("D")
assert len(mps)==160
UL,VL=data2("D")
assert len(UL)==40 and all(len(L)==2 and L[0]==L[1][::-1] and L[0][0]!=L[0][1] for L in UL)
EDGE=ua((1<<L[0][0])|(1<<L[0][1]) for L in UL)
X,A,_=model((0,0,0,0,0,1))
p=Counter(add(a,b) for a in A for b in A)
n=Counter(add(a,b,-1) for a in A for b in A)
assert sum(z==1 for z in p.values())==36 and all(z==1 or z%2==0 for z in p.values())
assert len(p)==243 and 243-len(n)==40
if r==0:
    a,b=masks(VL,(),4)
    assert a==0 and all(w.bit_count()==4 and v==1 for w,v in b.items())
P={v for v in list(product(range(3),repeat=5)) if v not in n}
E={(i,j) for i,u in enumerate(sorted(P)) for j,v in enumerate(sorted(P)) if i<j and norm(add(u,v,-1)) in set(X)}
assert len(E)==20 and len({i for a in E for i in a})==40
tried=checked=0
cap=0
hits=0
stats=Counter();ACT=Counter()
K=set(X)
iv={a:i for i,a in enumerate(V)}
FB=[sum(1<<j for j,y in enumerate(V) if x!=y and norm(add(x,y,-1)) in K) for x in V]
PReq=[{} for sign in (1,2)]
for sign,pm in zip((1,2),PReq):
 for i,a in enumerate(A):
  for j,b in enumerate(A):pm.setdefault(iv[add(a,b,sign)],[]).append((i,j))
FULL=(1<<243)-1
EE=[FULL^w^(1<<i) for i,w in enumerate(FB)]
T2=[[1<<iv[scale(2,add(x,y))] for y in V] for x in V]
from functools import lru_cache
@lru_cache(maxsize=200000)
def real(mask,k):
 def col(p):
  R=[];c=0
  while p:
   c+=1;q=p
   while q:
    b=q&-q;i=b.bit_length()-1;p^=b;q&=~(b|EE[i]);R.append((i,c))
  return R
 def dfs(p,k,L):
  if not k:return True
  if p.bit_count()<k:return False
  for i,c in reversed(col(p)):
   if c<k:return False
   p^=1<<i;u=p&EE[i]
   for v in L:u&=~T2[v][i]
   if dfs(u,k-1,L+[i]):return True
  return False
 return dfs(mask,k,[])
def bound(mask):
    q=0
    while mask:
      i=max(bits(mask),key=lambda j:(FB[j]&mask).bit_count())
      mask^=1<<i; t=FB[i]&mask;q+=1
      while t:
       b=t&-t;j=b.bit_length()-1
       mask^=b;t&=FB[j]&~b
    return q


tight=0;total=0
lib.ckprep(ua(v for x in FB for v in pk(x,4)))
lib.set_third(ia(iv[scale(2,add(x,y))] for x in V for y in V))
lib.check_stats.restype=ctypes.c_uint64
SS=Counter()
lib.caprow.restype=ctypes.c_uint64
lib.caphist.restype=ctypes.c_uint64
mid=int(argv[4]) if len(argv)>4 else 33+r+s
VH=[ps for ps in PReq[0].values() if len(ps)>=4]
PF=0 if mid==0 else mid-23-r-s
if not mid:mid=60
successes=0
for R,w in rmorbs(mps,r):
    tried+=1;total+=w
    c,M=masks(VL,R,s); c2,M2=masks(UL,R,s); cp0,MP=masks(VH,R,s)
    upper=c+max(sum(m for x,m in M.items() if (x&~y)==0) for y in closure(M,s))
    RR=sum(1<<b for b in R); RRset=set(R)
    required=[[sum(1<<j for k,j in pm.get(i,()) if k not in RRset) for i in range(243)] for pm in PReq]
    out=ua([0]*5)
    lib.searchR(s,ctypes.c_uint64(RR),c,c2,upper,mid,len(M),ua(M.keys()),ia(M.values()),len(M2),ua(M2.keys()),ia(M2.values()),len(MP),cp0,ua(MP.keys()),ia(MP.values()),PF,ua(required[0]),ua(required[1]),EDGE,ua(sum(1<<j for i,j in L if i not in RRset) for L in UL),out)
    tight+=out[0];checked+=out[1];hits+=out[2];cap=max(cap,out[3])
    for j in range(4):SS[j]+=lib.check_stats(j)
    for i in range(60):
      for j in range(60):
       v=lib.caphist(i,j)
       if v:stats[i,j]+=v
    for ix in range(out[4]):
      S=lib.caprow(ix)
      masks0=[sum(1<<i for i,w in enumerate(pm) if w&~S==0) for pm in required]
      T0,T1=masks0
      ub=tuple(bound(w) for w in masks0)
      assert sum(ub)>=mid
      u,v=map(lambda a:min(a,23),ub);pairs=[(x,mid-x) for x in range(mid-v,u+1)]
      if any(real(T0,x) and real(T1,y) for x,y in pairs):
       successes+=1
       print('N125 true independent survivor',r,s,R,list(bits(S)),ub,flush=True)
      ACT[ub]+=1
    if tried%20==0:print('N125 high coupled-footprint progress',r,s,tried,checked,hits,flush=True)
assert total==comb(36,r)
assert successes==0 and SS[3]==0,(r,s,mid,successes,SS[3])
print('intact Delta N125 high coupled-footprint trial',r,s,'orbits',tried,'tight',tight,'leaves',checked,'largest candidate',cap,'hits',hits,'caps',sorted(stats.items()),'actual',sorted(ACT.items()),'certificate',dict(SS),flush=True)
