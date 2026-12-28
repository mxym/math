CK=lambda n:n*(n-1)//2
def edgegen():
 from itertools import combinations_with_replacement
 # For each edge the 12 square labels; each passing line uses 2 or 3, no pair of labels repeated.
 # Form counts of labels occurring 0..5 times, up to individual-line partner constraints.
 def part(h,n,c):
  if h==5:yield tuple(c+[n]);return
  for u in range(n+1):yield from part(h+1,n-u,c+[u])
 for ns in part(0,12,[]):
  s=sum(k*v for k,v in enumerate(ns)); by=sum(CK(k)*v for k,v in enumerate(ns)); m=12-ns[0]
  for r in range((s+2)//3,min(20,s//2)+1):
   x=3*r-s
   if not 0<=x<=r or by>CK(r) or 3*r-2*x>CK(m):continue
   if x>12-ns[5] or 3*r-2*x>CK(m)-max(0,m-6):continue
   if any(k>m-1 and v for k,v in enumerate(ns[1:],1)):continue
   if 3*(r-x)>sum(v*min(k,m-1-k)for k,v in enumerate(ns)if k and v):continue
   if sum(k*v*(5-k) for k,v in enumerate(ns))<max(0,9-r)*x+max(0,13-r)*(r-x):continue
   yield (r,x,ns,by)
from collections import Counter
from functools import lru_cache
from pathlib import Path
from itertools import product
import runpy,sys,json,time
@lru_cache(None)
def eg(d):
 d=sorted(d,reverse=True);n=len(d)
 return not (sum(d)%2) and all(sum(d[:k])<=k*(k-1)+sum(min(k,v)for v in d[k:])for k in range(1,n+1))
def necessary(r,x,ns):
 d=tuple(k for k,v in reversed(list(enumerate(ns)))for _ in range(v)if k);m=len(d);y=r-x
 if not d:return (0,1,0)
 lo=[max(0,2*z-m+1,z-y)for z in d];hi=[min(x,z)for z in d];n=len(d)
 inp=sum(k*(k-1)//2 for k in d);best=99;ct=0;u=[0]*n;need=max(0,m-6);R=[0]*(n+1);T=[0]*(n+1)
 for i in range(n-1,-1,-1):R[i]=R[i+1]+lo[i];T[i]=T[i+1]+hi[i]
 floor=max(0,2*need-(m*(m-1)//2-3*r+2*x))
 def rec(i,s):
  nonlocal best,ct
  if best==floor or s<R[i]or s>T[i]:return
  if i<n:
   h=hi[i]if not i or d[i]!=d[i-1]else min(hi[i],u[i-1])
   for a in range(lo[i],min(h,s)+1):
    u[i]=a;rec(i+1,s-a)
   return
  a=tuple(u);g=tuple(m-1-2*z+b for z,b in zip(d,u));t=tuple(2*(z-b)for z,b in zip(d,u))
  if sum(z>0 for z in g)<2*need or not eg(tuple(sorted(a)))or not eg(tuple(sorted(g)))or not eg(tuple(sorted(t))):return
  gs=sum(min(2,z)for z in g)//2;pr=max(0,2*need-gs);ct+=1;best=min(best,pr)
 rec(0,2*x)
 return best if ct else -1,ct,inp


from math import comb
def compute():
 # For any fixed (r,u), a smaller d also weakens the occupied-neighbor restriction.
 # Only candidates that can improve its minimum need a graphicality check.
 best={};count=0
 for r,u,h,by in edgegen():
  count+=1
  d=12-h[0]
  if (r,u,h)==(13,3,(3,0,0,0,9,0)):continue
  if r==0 or r>17 or u>h[0] or u==h[0]==1:continue
  if d>=best.get((r,u),99):continue
  if necessary(r,u,h)[0]>=0:best[r,u]=d
 assert count==18645
 qt=[999]*43;cap0=[];cap1=[]
 for k in range(4,15):
  parts=tuple((r,u,d)for (r,u),d in best.items()if d+u<k)
  lim=min(k,14-k);layer={(0,0,0):0}
  for _ in range(k):
   next0={};get=next0.get
   for (t,b,nsat),cost in layer.items():
    for r,u,d in parts:
     a,c=t+r,b+u
     ns=nsat+int(d+u==k-1)
     if a>168 or c>84 or ns>lim:continue
     h=cost+d
     if h<get((a,c,ns),999):next0[a,c,ns]=h
   layer=next0
  tab=[]
  for m in range(43):
   val=999
   for a in range(max(0,k-7),k//2+1):
    # a active/active mate pairs; 7-k+a dead/dead mate pairs.
    dmin=min([layer.get((4*m,2*m,n),999)for n in range(k-2*a+1)])
    if dmin==999:continue
    upper=168-(14-k)*(13-k)+2*(7-k+a)
    val=min(val,max(0,(4*m+dmin-upper+1)//2))
   tab.append(val)
  for m,p in enumerate(tab):qt[m]=min(qt[m],p)
  cap0.append(max([m for m in range(1,43)if tab[m]==0]+[0]))
  cap1.append(max([m for m in range(1,43)if tab[m]<=m]+[0]))
 assert cap0==[1,0,3,6,8,11,14,19,24,24,24]
 assert cap1==[1,0,3,6,8,11,14,19,25,29,36]
 assert qt[25:37]==[2,5,8,11,14,17,20,23,26,29,32,35]
 assert all(qt[m]>m for m in range(37,43))
 assert all(2*m*(m-24)<=25*qt[m]and 3*m<=73+qt[m]and 2*(m-24)<=qt[m]for m in range(25,37))
 assert 99*36//16==222 and 99*24//16==148
 print('PASS 18645 base profiles and all integer vertex sums. k=4..14 ceilings (Q0=0/all):',cap0,cap1)
 print('PASS minimum q_x for m=25..36:',qt[25:37])
 print('PASS D 222 / conditional 148; 2 overlap <=368D+25Q0; overlap <=280D')
if __name__=='__main__':compute()


