from itertools import *
from collections import Counter
def walk(alpha):
 d=6-alpha;vec=[];allB=(1<<alpha)-1
 for m in range(1,1<<alpha):
  for v in product(range(7),repeat=d):
   if (m.bit_count()+sum(x*x for x in v)-4)%7==0:vec.append((m,v))
 n=len(vec);nb=[];bl=[];D=Counter();best=[];extreme=0
 for i,(m,v) in enumerate(vec):
  g=h=0
  for j,(k,w) in enumerate(vec):
   if i==j:continue
   z=((m&k).bit_count()+sum(x*y for x,y in zip(v,w)))%7
   if z==0 or (z==2 and not(m&k)):g|=1<<j
   if z==2:h|=1<<j
  nb.append(g);bl.append(h)
 def rec(C,K,used):
  nonlocal best,extreme
  if alpha+len(K)==8:
   assert alpha==4
   adj=[set()for _ in range(8)]
   for h,i in enumerate(K):
    for j in range(alpha):
     if vec[i][0]>>j&1:adj[j].add(alpha+h);adj[alpha+h].add(j)
    for l,j in enumerate(K[:h]):
     if bl[i]>>j&1:adj[alpha+h].add(alpha+l);adj[alpha+l].add(alpha+h)
   assert all(len(y)==2 for y in adj)
   reach={0};q=[0]
   while q:
    k=q.pop()
    for v in adj[k]-reach:reach.add(v);q.append(v)
   assert len(reach)==4;extreme+=1
  D[len(K)]+=1
  if len(K)>len(best):best=K
  while C:
   z=C&-C;i=z.bit_length()-1;C^=z
   mask=vec[i][0];cost=[j for j in range(alpha)if mask>>j&1]
   if any(used[j]>=4 for j in cost):continue
   nl=[u for u in K if bl[i]>>u&1]
   if any(bl[u]>>v&1 for u,v in combinations(nl,2)):continue
   if mask.bit_count()+len(nl)>4 or any(vec[u][0].bit_count()+sum(1 for j in K if bl[u]>>j&1)>=4 for u in nl):continue
   # maximal orthogonal basis size alpha; subset of outside vectors can replace their union of touched axes only if |independent subset| exceeds its size.
   bad=False
   for s in range(1<<len(K)):
    S=[i]+[j for h,j in enumerate(K)if s>>h&1]
    if any(bl[u]>>v&1 for u,v in combinations(S,2)):continue
    m0=0
    for u in S:m0|=vec[u][0]
    if len(S)>m0.bit_count():bad=True;break
   if bad:continue
   for j in cost:used[j]+=1
   rec(C&nb[i],K+[i],used)
   for j in cost:used[j]-=1
 rec((1<<n)-1,[],[0]*alpha)
 assert max(D)=={6:1,5:2,4:4,3:3}[alpha] and extreme==(12 if alpha==4 else 0)
 print(alpha,d,n,sorted(D.items()),'cap',alpha+len(best),'example',[vec[j]for j in best],flush=True)
for k in (6,5,4,3):walk(k)
