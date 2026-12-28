from itertools import combinations,permutations
from functools import lru_cache
def catalogue(lengths):
 es=list(combinations(range(8),2));C=[sum(1<<i for i in x)for x in combinations(range(8),4)]
 K=[{j for j,(a,b)in enumerate(es)if m>>a&1 and m>>b&1}for m in C]
 low=set();p=0
 for k in lengths:
  for a in range(k):low.add(tuple(sorted((p+a,p+(a+1)%k))))
  p+=k
 target=tuple(2-int(x in low)for x in es);assert sum(target)==48
 masks=[sum(1<<i for i,e in enumerate(K)if j in e)for j in range(28)]
 out=[];nodes=0
 def rec(rem,ok,seq):
  nonlocal nodes
  nodes+=1
  if not any(rem):
   assert len(seq)==8;out.append(tuple(sorted(C[i]for i in seq)));return
  for j,w in enumerate(rem):
   if not w:ok&=~masks[j]
  _,j=min((((ok&masks[j]).bit_count()-(w-1),j)for j,w in enumerate(rem)if w))
  inds=[i for i in range(70)if ok&masks[j] & (1<<i)]
  for Q in combinations(inds,rem[j]):
   nxt=list(rem)
   for i in Q:
    for s in K[i]:nxt[s]-=1
   if min(nxt)>=0:rec(nxt,ok&~masks[j],seq+Q)
 rec(target,(1<<70)-1,());assert len(out)==len(set(out))
 aut=[p for p in permutations(range(8))if {tuple(sorted((p[i],p[j])))for i,j in low}==low]
 ren=[[sum(1<<p[i]for i in range(8)if m>>i&1)for m in range(256)] for p in aut]
 reps={min(tuple(sorted(q[m]for m in x))for q in ren)for x in out}
 return len(out),sorted(reps),nodes
if __name__=='__main__':
 from runpy import run_path;from pathlib import Path;study=run_path(str(Path(__file__).with_name('calc.py')))['study']
 for l in [(8,),(5,3),(4,4)]:
  t,ls,n=catalogue(l);print(l,'raw',t,'nodes',n,'orbits',len(ls))
  for x in ls:print(x,study(x))
