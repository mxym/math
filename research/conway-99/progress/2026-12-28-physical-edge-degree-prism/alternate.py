from collections import Counter
from functools import lru_cache
from pathlib import Path
from itertools import product
import runpy,sys,json,time
@lru_cache(None)
def eg(d):
 q=sorted(d,reverse=True)
 while q and q[0]:
  a=q.pop(0)
  if a>len(q):return False
  for j in range(a):
   q[j]-=1
   if q[j]<0:return False
  q.sort(reverse=True)
 return True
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
def main():
 tmp=runpy.run_path(str(Path(__file__).resolve().with_name('slots.py')));e=tmp['edgegen']()
 stats=Counter();prices={};t=time.time()
 for i,(r,x,h,b)in enumerate(e):
  v,cc,_=necessary(r,x,h);stats[v]+=1;prices[i]=v
 print('degree-feasible/strict elimination & minimum actual prism histogram',stats,'seconds',time.time()-t)
 from hashlib import sha256
 assert len(prices)==18645 and sha256(bytes(prices[i]+1 for i in range(18645))).hexdigest()=='0a2d843113749c56e2ec90f557e701ff1670044d5bceed27167abd140c4c9519'
 for z in [(8,7,[7,0,0,3,2,0]),(8,7,[7,0,1,1,3,0]),(13,3,[3,0,0,0,9,0]),(13,3,[3,0,1,1,4,3]),(15,2,[2,0,0,0,7,3]),(17,1,[1,0,0,0,5,6]),(20,0,[0,0,0,0,0,12])]:print(z,necessary(*z))
if __name__=='__main__':main()
