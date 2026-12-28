from sym import *
from itertools import combinations
from collections import Counter
from pathlib import Path
XH=list(E0)
root=XH+[1,2,4,8];G=[z+tuple(10+j for j in g)for g,z in hperms()]
def tid(edge):return sum(1<<i for i in edge)
edges=[tid((i,j))for i,j in combinations(range(14),2)]
S=set();H=Counter()
for ee in combinations(edges,3):
 # private residual graph on 10 H and 4 unmarked L; connected components single edges, 3-paths.
 if any(sum(e>>i&1 for e in ee)>2 for i in range(14)):continue
 a=[0]*18
 for i in range(4):a[i]=1<<(i^1)
 for j,m in enumerate(root):
  a[4+j]=m
  for x in ids(m):a[x]|=1<<(4+j)
 for e in ee:
  u,v=tuple(ids(e));a[4+u]|=1<<(4+v);a[4+v]|=1<<(4+u)
 if any((a[i]&a[j]).bit_count()>2-int(a[j]>>i&1)for i,j in combinations(range(18),2)):continue
 # U/H which will be private positives of opposite reflections must be pairwise nonadjacent.
 if any(sum(e>>t&1 for t in trip)==2 for e in ee for trip in [(0,10,11),(1,12,13)]):continue
 S.add(tuple(sorted(ee)))
print('necessary F labelled',len(S),flush=True)
out=Path('gamma3.txt').open('w')
while S:
 e=min(S);im={tuple(sorted(perm(t,g)for t in e))for g in G};assert len(im-S)==0
 S-=im
 print(*(u for t in e for u in ids(t)),file=out);H[len(im)]+=1
print('orbits',H,flush=True)
