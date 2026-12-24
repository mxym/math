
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
n=int(sys.argv[1]);S=list(range(n-1)); pair=[(i,j)for i in range(n)for j in range(i)]
seen=set();ind={1:0,2:1,4:2}
for scales in I.product([1,2,4],repeat=n-1):
 M=[[0]*n for _ in range(n)]
 for i,j in pair:
  z=scales[j] if i==n-1 else scales[i]*scales[j]*(i-j)**2%7
  M[i][j]=M[j][i]=ind[z]
 k=canon(M)
 if k in seen:continue
 seen.add(k)
 print(json.dumps([len(seen)-1,k]),flush=True)
print('GRAMS',n,len(seen),file=sys.stderr)
