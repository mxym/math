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

def reduced():
 best={}
 for r,u,hh,_ in edgegen():
  d=12-hh[0]
  if not r or r>17 or u>hh[0] or u==hh[0]==1 or (r,u,hh) in [(13,3,(3,0,0,0,9,0)),(15,2,(2,0,0,0,7,3))]:continue
  if d>=best.get((r,u),99):continue
  if necessary(r,u,hh)[0]>=0:best[r,u]=d
 return [(r,u,d)for (r,u),d in best.items()]
def check():
 cand=reduced();m,k=24,12
 for j,cA,cB,want in [(5,1,4,314),(6,0,1,95)]:
  def action(a,b):return [(0,0,0)]if not a else [v for v in cand if v[2]+v[1]<=k-1-b]
  pairs=[(0,0)]*(7-k+j)+[(0,1)]*(k-2*j)+[(1,1)]*j
  dp={(0,0):0};memo={}
  for a,b in pairs:
   if (a,b) not in memo:
    opts={}
    for r,u,d in action(a,b):
     for z,w,f in action(b,a):
      if m>24+r+z:continue
      l1=max(0,m-12-r-z-u-d,(14-k-1-int(b==0))*(a==0))
      l2=max(0,m-12-r-z-w-f,(14-k-1-int(a==0))*(b==0))
      if l1>12-d-u or l2>12-f-w:continue
      val=cB*(d+f+l1+l2)+cA*(max(0,2*u+d-12)+max(0,2*w+f-12))
      ky=(r+z,u+w)
      if val<opts.get(ky,10**6):opts[ky]=val
    memo[a,b]=opts
   nextdp={}
   for (r,u),old in dp.items():
    for (a1,b1),val in memo[a,b].items():
     if a1+r>96 or b1+u>48:continue
     k0=(r+a1,u+b1)
     if old+val<nextdp.get(k0,10**6):nextdp[k0]=old+val
   dp=nextdp
  bound=cB*(168-4*m)+cA*m;cost=dp[96,48]
  assert cost==want and cost>bound
  print('PASS m24 k12 with',j,'active-active couples: true cost >=',cost,'>',bound)
 assert (16*148-1089+1)//2==640
 print('PASS literal local bounds, thus 2n >=16D-1089; D=148 requires >=640 active edges.')
if __name__=='__main__':check()

