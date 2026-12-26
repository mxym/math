from pathlib import Path
import json,sys,itertools
from math import comb
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
import numpy as np
six=Path(sys.argv[1])/'verify.py';old=Path(sys.argv[2])/'verify.py'
hhsrc=old.read_text().rsplit("if __name__=='__main__':",1)[0];ss=six.read_text().rsplit("if __name__=='__main__':",1)[0];base={};exec(hhsrc,base);wbase={};exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in [117]:'),wbase)
mo=[(e,1,m,c)for e,m,c,_ in wbase['both'](35,7,1,64)if wbase['walkcut'](35,7,e,1,m,c)];st,Mix=base['apply'](mo,base['wipt']())

assert [len(mo),st['short_hist'],st['walk_hist'],st['edge_mix'],len(Mix)]==[173,168,125,508,350]
import itertools,collections,sys
from functools import lru_cache
from math import comb
def weights(X,L,U):
 b=(66-X)//2-3; const=11*36**2+24*49**2-26*X
 @lru_cache(None)
 def rec(n,k,s,ml,sl,kl):
  if n==0:return [()] if (k,s)==(0,0)else []
  f=[]
  for m in range(1,min(7,n)+1):
   for v in range(min(6,7-m,s//m)+1):
    if m*v>4+v:continue
    for a in range(min(k,m,3)+1):
     if a and v>4:continue
     if(m,v,a)<(ml,sl,kl):continue
     f.extend((((m,v,a),)+t) for t in rec(n-m,k-a,s-m*v,m,v,a))
  return f
 for C in rec(11,3,2*b,1,0,0):
  r2=sum(m*(6-s)**2-4*k*(5-s)for m,s,k in C)
  cap=sum(comb(m,2)-comb(k,2) for m,s,k in C)
  hs=[(n2,n4,n6) for n6 in range(X//6+1) for n4 in range((X-6*n6)//4+1)for n2 in [(X-6*n6-4*n4)//2] if n2+n4+n6<=24 and n2<=cap and L<=const+r2+4*n2+16*n4+36*n6<=U]
  if not hs:continue
  yield C,hs
def quo(C):
 # true Q twin class quotient closed neighbor degree. Clique on all mark classes.
 m=[z[0]for z in C];s=[z[1]for z in C];a=[z[2]for z in C];N=len(C);allN=(1<<N)-1
 wt=[sum(m[j]for j in range(N)if X>>j&1)for X in range(1<<N)]
 row=[(1<<i)|sum(1<<j for j in range(N)if i!=j and a[i] and a[j])for i in range(N)]
 def rec(i):
  if i==N:
   if len(set(row))<N:return
   yield tuple(row);return
  left=7-s[i]-wt[row[i]]
  if left<0:return
  poss=(allN^((1<<(i+1))-1))&(allN^row[i]);t=poss
  while True:
   if wt[t]==left:
    if all(7-s[j]>=wt[row[j]]+(m[i]if t>>j&1 else 0)for j in range(i+1,N)):
     row[i]^=t
     for j in range(i+1,N):
      if t>>j&1:row[j]^=1<<i
     yield from rec(i+1)
     for j in range(i+1,N):
      if t>>j&1:row[j]^=1<<i
     row[i]^=t
   if t==0:break
   t=(t-1)&poss
 yield from rec(0)
# low vertex expansion and possible high columns
def expand(C,row):
 bins=[];I=[];T=0;bit=0
 for i,(m,s,k)in enumerate(C):
  I.extend([i]*m);bins.append(((1<<m)-1)<<bit);T|=((1<<k)-1)<<bit;bit+=m
 Q=[sum(bins[j]for j in range(len(C))if row[i]>>j&1) ^(1<<v)for v,i in enumerate(I)]
 R=[q&(~T) if T>>v&1 else q for v,q in enumerate(Q)]
 return Q,R,T
def masks(Q,R,T):
 E={(i,j):pos for pos,(i,j) in enumerate((i,j)for i in range(11)for j in range(i)if R[i]>>j&1)}
 M=[];cov=[0]*len(E)
 for wt in [2,4,6]:
  for U in itertools.combinations(range(11),wt):
   m=sum(1<<i for i in U)
   if(m&T).bit_count()>1:continue
   z=0;em=0
   for v in U:
    z^=Q[v]^(1<<v);a=m&R[v]
    if a.bit_count()!=1:break
    w=a.bit_length()-1;em|=1<<E[max(v,w),min(v,w)]
   else:
    if z==0:
     M.append((m,em,wt))
     for ed in range(len(E)):
      if em>>ed&1:cov[ed]|=1<<(len(M)-1)
 return M,cov

def hub_test(ds,ns,G):
 u=ds.index(8);N=[dd for dd,m in zip(ds,G[u])for _ in range(m)];assert len(N)==8
 D=sum(max(0,6-dd)*n for dd,n in zip(ds,ns));L=12-D;hh=sum(dd<7 for dd in N);g=len(N)-hh
 import itertools
 R=[]
 for i,j in itertools.combinations(range(8),2):
  a,b=N[i],N[j];U=[N[k]for k in range(8)if k!=i and k!=j];low=[d for d in U if d<7]
  if max(a,b)>=7 or not G[ds.index(a)][ds.index(b)] or a+b-4>L-hh:continue
  # deficit graph on N(u): each 7 has exactly one f/b neighbor; other nonmarks low l must realize missing degree 8-l via low-low and low to f/b only.
  if sum(8-d for d in low)-len(low)*(len(low)-1)>(8-a)+(8-b)-g:continue
  R.append((a,b,tuple(N)))
 return list(set(R))

stats=Counter();tab=Counter();last=[];slots={}
for no,(e,t,M,c,h,p) in enumerate(Mix):
 ds,ns,G,w,V,W,bd=p;r=(M-2*e-6*t)//2-4*c
 tv=sum(abs(a-ds[j])*G[i][j] for i,a in enumerate(ds)for j in range(i))
 assert 2*r>=tv
 if tv!=2*r:continue
 stats['zero']+=1
 if max(ds)==8:
  stats['hub']+=1;assert ns[ds.index(8)]==1 and set(ds)<=set(range(3,9))
  hs=hub_test(ds,ns,G)
  if hs:
   print('last colored hub:',no,hs,G)
   assert no==185 and hs==[(5,5,(5,5,6,6,7,7,7,7))] and ds==[8,5,6,7] and ns==[1,2,8,24] and G[1][2]==0 and G[1][1]==1
   last.append(no)
  continue
 assert max(ds)==7
 if min(ds)<6:
  stats['small']+=1
  assert 3<=min(ds)<=5 and min(ds)*(6-min(ds))>4
  continue
 assert ds==[6,7]and ns==[11,24]
 X=G[0][1];stats['regular']+=1
 a=b=cand=0
 for C,hs in weights(X,V,W):
  a+=1
  for z in quo(C):
   b+=1;Q,R,T=expand(C,z);K,parts=masks(Q,R,T)
   assert sum(v.bit_count()for v in R)==X
   if all(parts):cand+=1
 print('low closed-neighbour partitions, quotient graphs, all ordinary edges payable:',X,a,b,cand)
 slots[X]=(a,b,cand)
assert slots=={60:(52,0,0),52:(2414,0,0),44:(55,5,0)} and last==[185]
print('zero inventory:',dict(stats))
print('PASS every 117-edge one-triangle seven-direction 35-site support has positive square defect')
