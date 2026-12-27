#!/usr/bin/env python3
"""Local degree-table and inverse injection. Optional physical 23 boards replay with prior verify.py."""
from itertools import combinations
from collections import Counter
import sys,runpy
def main():
 assert 5*21+2*25-14*3==113
 assert 113+38-2*(7*5+2*2*5)==41
 for a in range(4):
  for d in (0,1):assert (56-a-d)-(2*(64+2*a)-3*30)==18-5*a-d
 for k in range(9):assert (k-2)*(k-3)//2==k*(k-1)//2-2*k+3
 if len(sys.argv)>1:
  env=runpy.run_path(sys.argv[1]);globals().update({c:env[c]for c in ['allm','pop','BOARDS']})
  H=Counter()
  for _,_,A in BOARDS:
   h,_=bs(A,allm(A)); H.update(h)
  assert H=={(2,1,True,True):37019,(3,1,True,True):4177,(3,1,False,True):1001,(4,1,False,True):255}
  print('physical slot masks, not extensions:', H)
 print('PASS genuine 238 path remainder and marked 341 transfer')
def pc(m):return m.bit_count()
def bs(A,D):
 H=Counter();by={}
 for mask in D:
  p=mask&127
  if pc(p)!=2:continue
  i,j=tuple(pop(p))
  if pc(A[i]&A[j])!=1:continue
  # xp and xq need unique common neighbour negative; named N -> local sum1; and other common neighbour negative
  if any(pc(A[u]&mask&~127)!=1 for u in (i,j)):continue
  R=p|(1<<25);full=[m|(((mask>>t)&1)<<25)for t,m in enumerate(A)]+[mask]
  F=[(3*((R>>s)&1)-pc(g&R))-(1 if s<7 else -1 if s<25 else 0)for s,g in enumerate(full)]
  assert set(F)<={-1,0,1}
  pos=sum((v==1)<<i for i,v in enumerate(F));assert pc(pos)==8
  s2=sum(pc(full[u]&pos)for u in pop(pos));assert s2%2==0
  a=s2//2;h=sum(pc(full[u]&pos)*(pc(full[u]&pos)-1)//2 for u in pop(pos))
  K=[pc(m&pos)for m in full];rB=18-5*a-h;cost=sum(((k-2)*(k-3)//2 if v==-1 else k*(k-1)//2 if v==0 else 0)for k,v in zip(K,F))
  def mincost(n,v,f):
   if not n:return 0 if not v else 10**6
   if v<0 or v>8*n:return 10**6
   k,r=divmod(v,n);return (n-r)*f(k)+r*f(k+1)
  cn=30-F.count(-1); kn=64+2*a-sum(k for k,v in zip(K,F)if v==-1)
  cz=61-F.count(0);kz=48-4*a-sum(k for k,v in zip(K,F)if v==0)
  add=mincost(cn,kn,lambda k:(k-2)*(k-3)//2)+mincost(cz,kz,lambda k:k*(k-1)//2)
  z=sorted(pop(pos&~R)); edges2=[(u,v)for u,v in combinations(z,2)if A[u]>>v&1];assert len(edges2)==a-2
  ok=all(pc(A[u]&A[v]&127)==1 and pc(A[u]&~127)==pc(A[v]&~127)==1 for u,v in edges2)
  H[a,h,rB-cost-add>=0,ok]+=1;by[mask]=rB-cost-add if ok else -99
 return H,by

if __name__=='__main__':main()
