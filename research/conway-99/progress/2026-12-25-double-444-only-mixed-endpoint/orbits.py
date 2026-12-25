from labels import frames
from collections import defaultdict,Counter
def canon(a,groups):
 while True:
  parts=[];change=False
  gm=[sum(1<<i for i in part)for part in groups]
  for part in groups:
   if len(part)==1:parts.append(part);continue
   s=defaultdict(list)
   for v in part:s[tuple((a[v]&g).bit_count()for g in gm)].append(v)
   change|=len(s)>1;parts.extend(s[k]for k in sorted(s))
  groups=parts
  if not change:break
 for ix,part in enumerate(groups):
  if len(part)>1 and any((a[v]&~(1<<u|1<<v))!=(a[u]&~(1<<u|1<<v)) for u in part for v in part): 
   return min(canon(a,groups[:ix]+[[u],[v for v in part if v!=u]]+groups[ix+1:]) for u in part)
 p=sum(groups,[]);return tuple(sum((a[v]>>w&1)<<i for i,w in enumerate(p))for v in p)
