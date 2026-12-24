from itertools import product,combinations
from collections import Counter
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
def sgn2(x):return 1 if x==2 else -1
def walk(alpha):
 av=range(alpha)
 V=[v for v in product(range(7),repeat=5) if next((x for x in v if x),7)<=3 and dot(v,v)==1 and all(v[i]in (0,2,5)for i in av)and any(v[i]for i in av)]
 n=len(V);ms=[sum(1<<i for i in av if v[i])for v in V]
 NN=[];PL=[];MI=[];O=[]
 for i,v in enumerate(V):
  nbs=pl=mi=o=0
  for j,w in enumerate(V):
   if i==j:continue
   u=dot(v,w)
   if not u:o|=1<<j
   elif u not in (2,5)or any(v[k] and w[k]and sgn2(v[k])*sgn2(w[k])*sgn2(u)>0 for k in av):continue
   elif u==2:pl|=1<<j
   else:mi|=1<<j
   nbs|=1<<j
  NN.append(nbs);PL.append(pl);MI.append(mi);O.append(o)
 D=Counter();best=[]
 def dfs(K,C):
  nonlocal best
  D[len(K)]+=1
  if len(K)>len(best):best=K
  while C:
   z=C&-C;i=z.bit_length()-1;C^=z
   W=C&NN[i];bad=False
   for j in K:
    if PL[i]>>j&1:W&=~((PL[i]&PL[j])|(MI[i]&MI[j]))
    if MI[i]>>j&1:W&=~((PL[i]&MI[j])|(MI[i]&PL[j]))
   # independent subset uses at least its size many removed basis axes
   Osel=[j for j in K if O[i]>>j&1]
   for l in range(1,min(alpha+1,len(Osel))+1):
    for T in combinations(Osel,l):
     if all(O[j]>>k&1 for j,k in combinations(T,2)):
      union=ms[i]
      for j in T:union|=ms[j]
      if union.bit_count()<l+1:bad=True;break
    if bad:break
   if not bad:dfs(K+[i],W)
 dfs([],2**n-1)
 assert (n,alpha+len(best))=={5:(20,9),4:(20,8),3:(62,7),2:(182,8)}[alpha]
 print(alpha,n,alpha+len(best),sorted(D.items()),flush=True)
for a in (5,4,3,2):walk(a)