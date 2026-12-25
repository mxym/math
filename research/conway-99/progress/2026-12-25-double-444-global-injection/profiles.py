from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from functools import lru_cache
import math
def profiles(a,g,fs,Q,R,num,detailed=False):
 F=fs[num];sg=[i for i in range(99)if F[i]>0]+[i for i in range(99)if F[i]<0]
 assert len(sg)==16
 full=sum(1<<i for i in sg); anchor=sum(1<<i for i,u in enumerate(sg)if u in R)
 out=[u for u in range(99)if not F[u]]
 def compress(mask):return sum((mask>>j&1)<<i for i,j in enumerate(sg))
 outreq=[compress(a[v]) for v in out];target=Counter(n&anchor for n in outreq)
 nbase=[compress(a[v])for v in sg]
 L,Ri=([e for e in combinations(I,2) if (nbase[e[0]]&nbase[e[1]]).bit_count()==1]for I in (range(8),range(8,16)))
 assert len(L)==len(Ri)==8
 alloc=[]
 for p,q in product(range(8),range(8,16)):alloc.append(2-(nbase[p]>>q&1))
 pm=[(1<<p)|(1<<q)for p,q in product(range(8),range(8,16))]
 dm=[[sum(1<<v for v in l+r)for r in Ri]for l in L]
 ok=[[all((m&nbase[v]).bit_count()<=1 for v in l+r)for r,m in zip(Ri,x)]for l,x in zip(L,dm)]
 pot=[0]+pm+list(sum(dm,[]));pot=set(pot)
 accept=defaultdict(list)
 for v,req in zip(out,outreq):
  forbid=0
  for i,u in enumerate(sg):
   if not (a[v]>>u&1) and (u in R or v in R or (fs[1-num][u] and fs[1-num][v]) or (a[v]&a[u]).bit_count()>=2):forbid|=1<<i
  for m in pot:
   if (req&~m)or(m&forbid):continue
   nb=a[v] | sum(1<<u for j,u in enumerate(sg)if m>>j&1)
   if nb.bit_count()>14:continue
   if any((nb&a[x]).bit_count()>2-((nb>>x)&1)for x in range(99)if x!=v):continue
   accept[m].append(v)
 c=[0,0,0,0];works=[]
 for pp in permutations(range(8)):
  if not all(ok[i][j]for i,j in enumerate(pp)):continue
  res=alloc[:]
  for i,j in enumerate(pp):
   for x,y in product(L[i],Ri[j]):res[8*x+y-8]-=1
  if min(res)<0:continue
  M=[0]*11+[k for k,n in zip(pm,res)for _ in range(n)]+[dm[i][j]for i,j in enumerate(pp)]
  c[0]+=1
  if Counter(m&anchor for m in M)!=target:continue
  c[1]+=1
  if any(n>len(accept[m])for m,n in Counter(M).items()):continue
  c[2]+=1
  occ={}; MM=sorted(M,key=lambda m:len(accept[m]))
  def add(k,V):
   for v in accept[MM[k]]:
    if v in V:continue
    V.add(v)
    if v not in occ or add(occ[v],V):occ[v]=k;return True
   return False
  if not all(add(k,set()) for k in range(83)):continue
  c[3]+=1;works.append((Counter(M),{v:[m for m in set(M) if v in accept[m]] for v in out}) if detailed else pp)
 return (sg,works) if detailed else (c,works)
