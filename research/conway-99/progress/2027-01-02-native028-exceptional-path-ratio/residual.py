from strips import *
from functools import lru_cache
def half(bits,e,ls,q):
 p=len(ls);n1=2*e-p;n2=len(bits);r=14-n2;EP=layout(e,p); EN=layout(e,q)
 PK=graph(n1,n2,EP,EN,bits)
 mask=(1<<n1)-1
 labels=[[(L if ls[j]==0 else (0,4,4,1,4,0,1,0))[u]-sum(((v>>(3*j))&7)==u for v in bits) for u in range(8)] for j in range(p)]
 want=[4+(PK[i]&mask).bit_count()-sum(v>>i&1 for v in bits) for i in range(n1)]
 assert sum(map(sum,labels))==r*p
 if min(want)<0 or max(want)>r:return False
 lim=[[2-((PK[i]>>j)&1)-(PK[i]&PK[j]).bit_count() for j in range(n1)] for i in range(n1)]
 groups=[[] for v in range(8)]
 for v in range(1<<n1):
  if v.bit_count()>4 or any((z&v).bit_count()>2 for z in bits):continue
  pts=[i for i in range(n1) if v>>i&1];pairs=list(combinations(pts,2))
  if any(not want[i] for i in pts) or any(lim[i][j]<1 for i,j in pairs):continue
  if any((PK[i]&v).bit_count()>2-(v>>i&1) for i in range(n1)):continue
  ls=[(v>>(3*j))&7 for j in range(p)]
  if any(ll[u]<=0 for ll,u in zip(labels,ls)):continue
  groups[ls[0]].append((v,ls,pts,pairs))
 order=sorted(range(8),key=lambda i:len(groups[i]))
 slots=[k for k in order for _ in range(labels[0][k])]
 assert len(slots)==r
 def rec(pos,low,used):
  if pos==r:return not any(want)
  k=slots[pos];left=r-pos
  for ix in range(low,len(groups[k])):
   v,ls,pts,pairs=groups[k][ix]
   if any(ll[u]<=0 for ll,u in zip(labels,ls)) or any((eq&v).bit_count()>2 for eq in used):continue
   if any(want[i]<1 for i in pts) or any(x==left and not (v>>i&1) for i,x in enumerate(want)):continue
   if any(lim[i][j]<1 for i,j in pairs):continue
   for i,j in pairs:lim[i][j]-=1
   for i in pts:want[i]-=1
   for ll,u in zip(labels,ls):ll[u]-=1
   if rec(pos+1,ix if pos+1<r and slots[pos+1]==k else 0,used+[v]):return True
   for ll,u in zip(labels,ls):ll[u]+=1
   for i in pts:want[i]+=1
   for i,j in pairs:lim[i][j]+=1
  return False
 return rec(0,0,[])
