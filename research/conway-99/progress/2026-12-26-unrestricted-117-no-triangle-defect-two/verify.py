from pathlib import Path
import json,sys,itertools
from math import comb
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
import numpy as np
six=Path(sys.argv[1])/'verify.py';old=Path(sys.argv[2])/'verify.py'
hhsrc=old.read_text().rsplit("if __name__=='__main__':",1)[0];ss=six.read_text().rsplit("if __name__=='__main__':",1)[0];base={};exec(hhsrc,base);wbase={};exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in [117]:'),wbase)
mo=[(e,0,m,c)for e,m,c,_ in wbase['both'](35,7,0,64)if wbase['walkcut'](35,7,e,0,m,c)];st,Mix=base['apply'](mo,base['wipt']())
import itertools,collections,sys
from functools import lru_cache
from math import comb
def weights(X,L,U):
 b=(66-X)//2; const=11*36**2+24*49**2-26*X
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
 for C in rec(11,0,2*b,1,0,0):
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
def cover(M,cov,hs):
 if any(not a for a in cov):return False
 n=len(cov);VM=(1<<len(M))-1;ALL=(1<<n)-1
 active=[sum(1<<k for k,mm in enumerate(M)if mm[2]==j)for j in [2,4,6]]
 bad=[sum(1<<k for k,mm in enumerate(M)if mm[1]&em)for _,em,_ in M]
 def rec(mask,E,H):
  if E==0:return H==(0,0,0)
  for ii,c in enumerate(H):
   if c==0:mask&=~active[ii]
   elif (mask&active[ii]).bit_count()<c:return False
  y=min((mask&cov[e]for e in range(n)if E>>e&1),key=int.bit_count)
  while y:
   b=y&-y;j=b.bit_length()-1;y^=b;w=M[j][2]//2-1
   hh=list(H);hh[w]-=1
   if hh[w]>=0 and rec(mask&~bad[j],E&~M[j][1],tuple(hh)):return True
  return False
 return any(rec(VM,ALL,h)for h in hs)

assert [len(mo),st['short_hist'],st['walk_hist'],st['edge_mix'],len(Mix)]==[233,220,140,2031,1905]
tab=Counter();end={}
for no,(e,t,M,c,h,p)in enumerate(Mix):
 ds,ns,G,w,V,W,bd=p;r=(M-2*e)//2-4*c
 defect=r-sum(abs(a-ds[j])*G[i][j]for i,a in enumerate(ds)for j in range(i))//2
 assert t==0 and 2<=min(ds) and max(ds)==7 and sum(ds[i]*ns[i]for i in range(len(ds)))==234 and defect>=0
 if defect<=1:tab[defect]+=1
 if defect!=0 or ds!=[6,7]:continue
 X=G[0][1];a=b=u=v=0
 for C,hs in weights(X,V,W):
  a+=1
  for z in quo(C):
   b+=1;Q,R,T=expand(C,z);mm,parts=masks(Q,R,T)
   if all(parts):u+=1;v+=int(cover(mm,parts,hs))
 end[X]=(a,b,u,v)
print('mother:',len(mo),st['short_hist'],st['walk_hist'],st['edge_mix'],len(Mix))
print('zero and one totals:',dict(tab))
print('zero-defect two-degree populations, quotients, separately-covered, jointly-covered:',end)
assert end=={66:(37,0,0,0),58:(383,93,0,0),50:(223,24,4,0),42:(0,0,0,0)}
print('PASS: every triangle-free 117-edge seven-direction 35-site support has total square defect at least two')
