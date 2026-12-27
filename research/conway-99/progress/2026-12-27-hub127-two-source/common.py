#!/usr/bin/env python3
"""Exact p-link 127 triangle and inverse-two certificate. Standard Python only."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
def inds(m):
 while m:
  l=m&-m;yield l.bit_length()-1;m-=l
def bm(ns):return sum(1<<i for i in ns)
Cases=[[5,[4205440,8410496,16877184,17695488,5381120,10786816,3760128,2055,4107,1037,534,177,306,65,66,36,68,24,40,72,80,96,17,34,12],[5537994,8560980,29885537]],[8,[58240,4263296,8783488,21500672,9452544,19027968,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,10,20,40],[4368460,13648482,25362769]],[8,[58240,4263296,8783488,21500672,9452544,19027968,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,10,20,40],[5382754,12634188,25362769]],[10,[58240,4263296,8783488,25694976,17841152,6445056,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,34,12,24],[4858196,10511434,30408929]],[10,[58240,4263296,8783488,25694976,17841152,6445056,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,34,12,24],[4858196,16958538,30408929]],[10,[58240,4263296,8783488,25694976,17841152,6445056,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,34,12,24],[10511434,16990548,30408929]]]
def add(F,m):
 return tuple(v|(((m>>j)&1)<<len(F))for j,v in enumerate(F))+(m,)
def pair_rows(F):
 return [(i,j,2-(F[i]>>j&1)-(F[i]&F[j]).bit_count())for i,j in combinations(range(len(F)),2)]

def plusp(A,t,cap=0,saves=False):
 F=tuple(A)
 for m in t:F=add(F,m)
 p=6;C=A[p];Yneg=(1<<25)-128;U=127|7<<25
 R=Yneg&~C;A3=C&~(t[0]|t[1]|t[2]);I=C^A3
 loose=list(inds(A3));gr=[0]*3;OO=0;xx=0;clean=0
 for i in inds(R):
  k=sum(m>>i&1 for m in t)
  if k==0:OO|=1<<i
  elif k==1:
   j=next(j for j,m in enumerate(t)if m>>i&1);gr[j]|=1<<i
   if (A[i]&127).bit_count()==2:clean|=1<<i
  else:xx|=1<<i
 assert OO.bit_count()==xx.bit_count()==clean.bit_count()==3
 assert all(q.bit_count()==2 for q in gr)
 origin=tuple(OO|sum(gr)for _ in (0,))
 var=OO|bm(i for m in gr for i in inds(m));possible=[]
 rs=pair_rows(F);ban=[0]*28
 for i,j,k in rs:
  if k==0:ban[i]|=1<<j;ban[j]|=1<<i
 for n in range(5):
  forb=clean if n<3 else 0;may=var&~forb
  bank=[]
  for T in combinations(inds(may),2+(n>=3)):
   b=bm(T);m=b|(1<<p)|((1<<loose[n])if n<3 else 0)
   if any((m&g).bit_count()>1 for g in gr):continue
   if any(ban[i]&m for i in inds(m)):continue
   if any((f&m).bit_count()+(m>>i&1)>2 for i,f in enumerate(F)):continue
   bank.append(m)
  possible.append(bank)
 need2=OO;need1=var&~OO;arr=[];res=[];tot=0
 def step(n,one,two):
  nonlocal tot
  if n==5:
   if two or one:return
   ff=F
   for j,m in enumerate(arr):ff=add(ff,m|((1<<31)if j==4 else 0))
   if any(u<0 for _,_,u in pair_rows(ff)):return
   tot+=1
   if saves:res.append(tuple(arr))
   return
  for m in possible[n]:
   if n==4 and m<=arr[3]:continue
   b=m&var
   if b&~(one|two):continue
   if any((m&s).bit_count()+(k==3 and n==4)>2 for k,s in enumerate(arr)):continue
   arr.append(m);step(n+1,(one&~b)|(two&b),two&~b);arr.pop()
   if cap and tot>=cap:return
 step(0,need1,need2)
 return [len(x)for x in possible],tot,res

def skeleton(A,t,arr):
 F=tuple(A)
 for m in t:F=add(F,m)
 for i,m in enumerate(arr):F=add(F,m|((1<<31)if i==4 else 0))
 C=A[6];a=list(inds(C&~(t[0]|t[1]|t[2])));I=[next(inds(m&C))for m in t]
 # canonical noncentral tip codes 0..13 (two in each matched pair)
 labs={6:-1}
 for i in range(3):
  labs[25+i]=2*i;labs[I[i]]=2*i+1
  labs[a[i]]=6+2*i;labs[28+i]=7+2*i
 labs[31]=12;labs[32]=13
 pt=bm(i for i in labs if i!=6);rel=[]
 root=F[6]
 def tip(k):return labs[k]
 pp=[];nn=[];edges=set()
 for j in range(25):
  if j in labs:rel.append(labs[j]);continue
  slot=tuple(sorted(labs[i]for i in inds(F[j]&root)));assert len(slot)==2
  rel.append(slot)
 for i in range(25):
  if i in labs:continue
  for j in range(i):
   if j not in labs and F[i]>>j&1:edges.add((i,j))
 # Clean (non-spoke) X*hole labels for this template:
 c=[]
 for i in range(3):
  vv=[j for j in range(7,25)if (t[i]>>j&1)and j not in labs and (A[j]&127).bit_count()==2 and (sum(int(bool(q>>j&1))for q in t)==1)]
  assert len(vv)==1 and 2*i in rel[vv[0]]
  k=next(j for j in rel[vv[0]]if j!=2*i);assert k in(12,13);c.append(k-12)
 return rel,edges,c
labels={(i,j):15+k for k,(i,j)in enumerate((x for x in combinations(range(14),2)if (x[0]>>1)!=(x[1]>>1)))}
def moves():
 for active in permutations(range(3)):
  for dormant in permutations(range(3)):
   for flip in range(8):
    for h in range(2):
     f=[]
     for i in range(3):f+= [2*active[i]+((flip>>i&1)^d)for d in range(2)]
     for i in range(3):f+= [6+2*dormant[i]+d for d in range(2)]
     f +=[12+h,13-h]
     yield f
def scale(skel,f,keepadj):
 rel,edges,c=skel
 def tx(rr):
  if rr==-1:return 0
  if isinstance(rr,int):return 1+f[rr]
  return labels[tuple(sorted(f[k]for k in rr))]
 ids=[tx(rr)for rr in rel];P=bm(ids[:7]);N=bm(ids[7:25]);xt=bm(1+f[2*i]for i in range(3))
 # W negative on exactly 6 of 12 slots H x active tips; a weight-three word suffices
 z=sum(1<<f[2*i]for i in range(3)if c[i]^(f[12]&1)==0)
 hw=3-z.bit_count()
 # encode known adjacency on the 18 remote labels:
 if keepadj:
  K=(N|P)&~((1<<15)-1)
  es=tuple(tuple(sorted((ids[i],ids[j])))for i,j in sorted(edges))
 else:K=0;es=()
 for chosen in combinations((f[1],f[3],f[5]),hw):
  yield (P,N,xt,z|bm(chosen),K,es)

def fieldbits(P,N,X,w):
 H=(12,13);A=(6,8,10);B=(7,9,11)
 edge=lambda i,j:labels[tuple(sorted((i,j)))]
 vp=bm([1+i for i in B+H]+[edge(i,j)for i,j in combinations(A,2)])
 vn=bm([0]+[1+i for i in A]+[edge(i,j)for i,j in combinations(B,2)]+[edge(i,j)for i in B for j in H]+[edge(i,12+int(not(w>>i&1)))for i in range(6)])
 rem=((1<<99)-1)^((1<<15)-1);lo=rem;hi=0
 def add(a,b):
  nonlocal lo,hi
  hi^=b^(lo&a);lo^=a
 add(vp|vn,vn);add(N,N);add(X,X)
 for i in inds(X):add(tipneighbors[i-1],tipneighbors[i-1])
 return lo,hi
tipneighbors=[1|(1<<(1+(i^1)))|bm(k for t,k in labels.items()if i in t)for i in range(14)]
def dotr(r,s):
 a,b=r;c,d=s
 return(a&c).bit_count()+2*((b&c).bit_count()+(a&d).bit_count())+4*(b&d).bit_count()
def restrict(p,r):return(p&r[0]).bit_count()+2*(p&r[1]).bit_count()
def checkoverlay(P,pp,r,s,K,E,kk,ee):
 for pos,rr,core,ed in [(P,r,kk,ee),(pp,s,K,E)]:
  pc=pos&core;left=(pos&~(core|((1<<15)-1))).bit_count()
  for j in inds(core):
   forced=(Rp[j-15]&pos).bit_count()+sum(((a==j and pc>>b&1)or(b==j and pc>>a&1)) for a,b in ed)
   num=(rr[0]>>j&1)+2*(rr[1]>>j&1)
   if num<forced or num>forced+left:return False
 return True
Rp=[bm((i+1,j+1))for i,j in labels]

def diagrams():
 for ti,(_,A,t) in enumerate(Cases):
  for di,arr in enumerate(plusp(A,t,saves=True)[2]):
   for q in scale(skeleton(A,t,arr),list(range(14)),True):yield ti,di,q
H=(12,13); A3=(6,8,10);B3=(7,9,11);R=list(labels)
all99=(1<<99)-1;tip15=(1<<15)-1
def edge(i,j):return labels[tuple(sorted((i,j)))]
def seed(q):
 P,N,X,w,K,E=q; Vp=bm([1+i for i in B3+H]+[edge(i,j)for i,j in combinations(A3,2)])
 Vn=bm([0]+[1+i for i in A3]+[edge(i,j)for i,j in combinations(B3,2)]+[edge(i,j)for i in B3 for j in H]+[edge(i,12+int(not(w>>i&1)))for i in range(6)])
 tip=[1|1<<(1+(t^1))|bm(u for ij,u in labels.items() if t in ij)for t in range(14)]
 C=list(range(15))+list(inds(K));O=list(inds(all99^(tip15|K)));cc=len(C);E=set(E)
 def known(i,j):
  if i>j:return known(j,i)
  if i==j:return 0
  if not i:return j<15
  if i<15:return tip[i-1]>>j&1
  return(i,j)in E
 G=[bm(k for k,j in enumerate(C)if known(i,j))for i in C]
 p=[P>>i&1 for i in range(99)];n=[N>>i&1 for i in range(99)]
 y=[p[i]-n[i]for i in range(99)]
 dp=[3]+[-1]*14+[0]*84
 v=[(Vp>>i&1)-(Vn>>i&1)for i in range(99)]
 z=[v[i]+dp[i]-y[i]for i in range(99)]
 ax=[sum(tip[t-1]>>i&1 for t in inds(X))for i in range(99)]
 r=[v[i]+3*n[i]+3*(X>>i&1)-ax[i]+dp[i]+1 for i in range(99)]
 assert sum(z)==-11 and sum(i*i for i in z)==31 and sum(r)==98 and sum(i*i for i in r)==182
 bans=[bm(j for j,h in enumerate(G)if j!=i and (g&h).bit_count()+(g>>j&1)==2)for i,g in enumerate(G)]
 cm=lambda phys:bm(k for k,i in enumerate(C)if phys>>i&1)
 def forbid(m):
  d=0
  for i in inds(m):d|=bans[i]
  return d
 pk=list(inds(cm(P&K)));nk=list(inds(cm(N&K)));bP=[None]*7;bN=[None]*13
 for v0,table in [(pk,bP),(nk,bN)]:
  for k in range(len(table)):
   ls=[]
   for a in combinations(v0,k):
    u=bm(a);f=forbid(u)
    if not f&u:ls.append((u,f))
   table[k]=ls
 n0=cm(N&tip15);ZP=bm(i for i,k in enumerate(C)if z[k]>0);ZN=bm(i for i,k in enumerate(C)if z[k]<0 and (k<15 or p[k]));root2=bm(i for i,k in enumerate(C)if z[k]>0 and r[k]!=2)
 pool={}
 for e in O:
  tips=bm(t+1 for t in R[e-15]);ban=forbid(tips);np0=r[e];nn0=np0+2-(n0&tips).bit_count();dom=[]
  if 0<=nn0<=12:
   ps=[(a,f)for a,f in bP[np0]if not a&ban];ns=[u for u,f in bN[nn0]if not u&ban]
   for a,f in ps:
    for u in ns:
     if f&u:continue
     m=tips|a|u
     if any((m&g).bit_count()+(m>>j&1)>2 for j,g in enumerate(G)):continue
     if z[e]>0 and ((m&ZP).bit_count()>1 or (r[e]!=2 and m&root2)):continue
     if z[e]<0 and m&ZN:continue
     dom.append(m)
  pool[e]=dom
 return C,G,pool,(p,n,y,z,r,v)
