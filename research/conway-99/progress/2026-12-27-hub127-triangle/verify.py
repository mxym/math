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
def candidates(commute=True):
 S=[]
 counts=[]
 for tid,(sig,A,t)in enumerate(Cases):
  bunch=plusp(A,t,saves=True)[2];counts.append(len(bunch))
  for arr in bunch:S.append(skeleton(A,t,arr))
 assert counts==[26,18,18,68,40,64],counts
 id=list(range(14));first={q for s in S for q in scale(s,id,True)}
 grp={}
 for f in moves():
  if tuple(f)==tuple(id):pass
  for s in S:
   for q in scale(s,f,True):grp.setdefault(q[3],set()).add(q)
 print('first normalized/second all poses',len(first),sum(map(len,grp.values())),flush=True)
 assert len(first)==702 and sum(map(len,grp.values()))==404352
 hist=Counter();sur={};rgrp={};tri=Counter()
 for P,N,X,w,K,E in first:
  U=P|X;adj=[]
  for pp,nn,xx,_,kk,ee in grp[w]:
   if (pp,nn)==(P,N):continue
   g=(X^xx).bit_count()//2;hist[(g,'total')]+=1
   d=(P^pp).bit_count()+(N^nn).bit_count()+2*((P&nn).bit_count()+(N&pp).bit_count())
   if not d or d%14:continue
   a=(P&(pp|xx)).bit_count()-(N&(pp|xx)).bit_count()
   b=(pp&U).bit_count()-(nn&U).bit_count()
   if a!=b or 3*d!=14*(7-a):continue
   hist[(g,'Gram')]+=1
   common=K&kk
   if any(common>>i&common>>j&1 and (i,j)not in ee for i,j in E)or any(common>>i&common>>j&1 and(i,j)not in E for i,j in ee):continue
   hist[(g,'overlay')]+=1
   k=(P,N,X,w);l=(pp,nn,xx,w)
   if k not in rgrp:rgrp[k]=fieldbits(*k)
   if l not in rgrp:rgrp[l]=fieldbits(*l)
   r,s=rgrp[k],rgrp[l];cross=restrict(P,s)
   if cross!=restrict(pp,r)or dotr(r,s)!=12*(P&pp).bit_count()-cross+98:continue
   hist[(g,'degreeGram')]+=1
   if not checkoverlay(P,pp,r,s,K,E,kk,ee):continue
   hist[(g,'degreeOverlay')]+=1
   if g==2:adj.append((pp,nn,xx,w,kk,ee))
   sur[(g,d)]=sur.get((g,d),0)+1
  for (p1,n1,x1,_,k1,e1),(p2,n2,x2,_,k2,e2) in combinations(adj,2):
   if (x1^x2).bit_count()!=4:continue
   tri['orients']+=1
   dd=(p1^p2).bit_count()+(n1^n2).bit_count()+2*((p1&n2).bit_count()+(p2&n1).bit_count())
   if dd!=42:continue
   tri['42']+=1;com=k1&k2
   if any(com>>i&com>>j&1 and (i,j)not in e2 for i,j in e1)or any(com>>i&com>>j&1 and(i,j)not in e1 for i,j in e2):continue
   r1=rgrp[(p1,n1,x1,w)];r2=rgrp[(p2,n2,x2,w)];cross=restrict(p1,r2)
   if cross!=restrict(p2,r1)or dotr(r1,r2)!=12*(p1&p2).bit_count()-cross+98:continue
   if not checkoverlay(p1,p2,r1,r2,k1,e1,k2,e2):continue
   tri['3pair']+=1
   # column-wise known union of all three diagrams, enforce fixed positive-degree totals
   c3=[(P,rgrp[(P,N,X,w)],K,E),(p1,r1,k1,e1),(p2,r2,k2,e2)]
   good=True
   for j in inds(K|k1|k2):
    con=0;yes=Rp[j-15]
    for ps,rs,kg,eg in c3:
     if kg>>j&1:
      con|=kg
      for i,l in eg:
       if i==j:yes|=1<<l
       elif l==j:yes|=1<<i
    for ps,rs,kg,eg in c3:
     need=restrict(1<<j,rs);lo=(ps&yes).bit_count()
     if not lo<=need<=lo+(ps&~(con|((1<<15)-1))).bit_count():good=False;break
    if not good:break
   if good:tri['global']+=1
 print('triple',tri,flush=True)
 print('census',hist,'survivors',sur,flush=True)
 assert [hist[g,'total'] for g in range(4)]==[1969248,5256576,5256576,1971216]
 assert [hist[g,'Gram'] for g in range(4)]==[163929,428260,282310,185436]
 assert [hist[g,'overlay'] for g in range(4)]==[2976,0,120144,185436]
 assert sur=={(2,42):11714,(3,42):185436}
 assert tri=={'orients':71396,'42':1716} and not tri['3pair']
 print('PASS: no three distinct physical sources share the same 127.')
 return hist,sur

candidates()
