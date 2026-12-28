from pathlib import Path
import runpy
shapes=runpy.run_path(str(Path(__file__).resolve().with_name('layouts.py')))['shapes']
from itertools import permutations,product
from collections import Counter
import time
def boards():
 m=8;F=shapes(8,10,2)[1][0][0];leave={(0,1),(2,3)};single=F[:2];void=(8,9,10,11);U=(8,9);act=tuple(range(4,8))
 def mates(chi):return [a for a in permutations(void)if all(not((x in w)and(y==l))for x,y in zip(act,a)for w,l in zip(single,chi))]
 keys=sorted((pi,a,b)for pi in permutations(void,2)if all(x!=y for x,y in zip(pi,U))for a in mates(U)for b in mates(pi));iv={z:i for i,z in enumerate(keys)};gs=[]
 for h in permutations(range(8)):
  iff=lambda z:tuple(sorted(h[i]for i in z))
  if {iff(q)for q in leave}!=leave or {iff(q)for q in F}!=set(F):continue
  gs.append((tuple( F.index(iff(w))for w in single), tuple(h[i]for i in act)))
 def trans(st,h,g,flip):
  pi,a,b=st;u,v=(U,pi)if not flip else(pi,U);mu,mv=(a,b)if not flip else(b,a)
  for sig in permutations(void):
   M=dict(zip(void,sig))
   if any(M[l]!=8+h[t]for t,l in enumerate(u)):continue
   pv=[None]*2;na=[None]*4;nb=[None]*4
   for t,l in enumerate(v):pv[h[t]]=M[l]
   for i,j in enumerate(g):na[j-4]=M[mu[i]];nb[j-4]=M[mv[i]]
   yield tuple(pv),tuple(na),tuple(nb)
 seen=set();res=[]
 for i,q in enumerate(keys):
  if i in seen:continue
  orb={iv[w]for h,g in gs for phi in(0,1)for w in trans(q,h,g,phi)};assert i==min(orb)and not seen&orb;seen|=orb;res.append((i,len(orb)))
 assert seen==set(range(len(keys)));print('r10,u2 physical',len(keys),'orbits',len(res),Counter(s for i,s in res),'degreegroup',len(gs),flush=True);return F,keys,res
if __name__=='__main__':print(boards()[2][:20])
