
import itertools as I,json,sys
from collections import Counter
from functools import lru_cache
def canon(M):
 n=len(M); col=[0]*n
 while 1:
  sh=[(col[i],tuple(sorted((col[j],M[i][j])for j in range(n)if i!=j)))for i in range(n)]
  mp={s:i for i,s in enumerate(sorted(set(sh)))};cc=[mp[a]for a in sh]
  if cc==col:break
  col=cc
 cells=[[i for i in range(n)if col[i]==k]for k in set(col)]
 return min(tuple(M[p[i]][p[j]] for i in range(n)for j in range(i))for vv in I.product(*(I.permutations(a)for a in cells))for p in [sum(map(list,vv),[])])

n=int(sys.argv[1]);W=(1,2,4);P=list(I.product(range(7),repeat=2));norm=lambda p,q:sum((x-y)**2 for x,y in zip(p,q))%7
a=(0,0);b=(1,0);K=[t for t in P if norm(a,t)in W and norm(b,t)in W];seen=set();index={1:0,2:1,4:2}
for rr in I.combinations(K,n-3):
 pts=[a,b,*rr]
 if any(norm(x,y) not in W for x,y in I.combinations(rr,2)):continue
 for pack in I.product(W,repeat=n):
  fac,*scales=pack
  M=[[0]*n for i in range(n)]
  for i,j in I.combinations(range(n),2):
   w=scales[i] if j==n-1 else fac*scales[i]*scales[j]*norm(pts[i],pts[j])%7
   M[i][j]=M[j][i]=index[w]
  key=canon(M)
  if key in seen:continue
  seen.add(key);print(json.dumps([len(seen)-1,key]),flush=True)
print('GRAM',n,len(seen),file=sys.stderr)
