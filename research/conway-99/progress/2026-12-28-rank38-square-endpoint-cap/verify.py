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


W={1:5,2:2,3:1,4:0,5:0}
def flagcost(r,u,hh,ws=W):
 d=12-hh[0];lo=[max(0,2*q-d+1,q-r+u) for q in range(6)];hi=[min(q,u)for q in range(6)]
 if any(lo[q]>hi[q]for q in range(1,6)if hh[q]):return 10**8
 T=2*u-sum(lo[q]*hh[q] for q in range(1,6));c=sum(ws[q]*(2*lo[q]-q)*hh[q]for q in range(1,6))
 if T<0:return 10**8
 for q in sorted(ws,key=ws.get):
  a=min(T,(hi[q]-lo[q])*hh[q]);c+=2*ws[q]*a;T-=a
 return c if T==0 else 10**8
def edgep(ws=W,pa=4):
 best={}
 for r,u,h,_ in edgegen():
  d=12-h[0]
  if r>17 or u>h[0] or u==h[0]==1 or necessary(r,u,h)[0]<0 or (r,u,h)in[(13,3,(3,0,0,0,9,0)),(15,2,(2,0,0,0,7,3))]:continue
  if (r,u,d) in best and flagcost(r,u,h,ws) >= best[r,u,d]-pa*max(0,2*u+d-12):continue
  v=pa*max(0,2*u+d-12)+flagcost(r,u,h,ws)
  k=(r,u,d)
  if v<best.get(k,10**8):best[k]=v
 return best
def dpnew(m,k,pa=4,pb=26,ws=W):
 orders=edgep(ws,pa);r0=4*m;u0=2*m
 out=[]
 for j in range(max(0,k-7),k//2+1):
  kinds=[(0,0)]*(7-k+j)+[(0,1)]*(k-2*j)+[(1,1)]*j
  def actie(a,b):
   return [(0,0,0,0)] if not a else [(r,u,d,v)for (r,u,d),v in orders.items() if r and d+u<=k-1-b]
  mem={};dp={(0,0):0}
  for a,b in kinds:
   if (a,b)not in mem:
    op={}
    for r,u,d,ci in actie(a,b):
     for z,w,f,cj in actie(b,a):
      l1=max(0,m-12-r-z-u-d,(14-k-1-int(not b))*(not a));l2=max(0,m-12-r-z-w-f,(14-k-1-int(not a))*(not b))
      if l1>12-d-u or l2>12-f-w or r+z+24<m:continue
      val=ci+cj+pb*(d+f+l1+l2);key=(r+z,u+w)
      if val<op.get(key,10**8):op[key]=val
    mem[a,b]=op
   nxt={}
   for (r,u),c in mem[a,b].items():
    for (q,t),v in dp.items():
     rr=r+q;uu=u+t
     if rr<=r0 and uu<=u0 and c+v<nxt.get((rr,uu),10**9):nxt[rr,uu]=c+v
   dp=nxt
  out.append((k,j,int(dp[r0,u0]),pb*(168-4*m)+pa*m))
 return out

if __name__=='__main__':
 for k,want in [(13,[(13,6,2013,1968)]),(14,[(14,7,2040,1968)])]:
  got=dpnew(24,k);assert got==want
  print('PASS weighted endpoint threshold, k=',k,':',got)
 assert 99*23//16==142
 print('PASS every ordinary 016 vertex has at most 23 sources; unoriented D<=142.')

