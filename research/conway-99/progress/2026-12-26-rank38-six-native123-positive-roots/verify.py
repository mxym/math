from itertools import combinations, permutations
from collections import Counter
from math import comb
pts=tuple(range(6));pairs=list(combinations(pts,2))
def catalog(j):
 A={0,1,2};B={3,4,5}if j==0 else {0,3,4}
 cap=[2-int(set(q)<=A)-int(set(q)<=B)for q in pairs]
 rem=[6-int(i in A)-int(i in B)for i in pts]
 group=[]
 for g in permutations(pts):
  if {frozenset(g[i]for i in s)for s in (A,B)}=={frozenset(A),frozenset(B)}:
   group.append([pairs.index(tuple(sorted((g[i],g[k]))))for i,k in pairs])
 rows=[];orbit={};counts=Counter()
 def h(seq):
  t=len(seq)
  if t==15:
   if any(rem):return
   v=tuple(seq);rows.append(v)
   can=min(tuple(v[i]for i in g)for g in group)
   z2=sum(c-y==2 for c,y in zip(cap,v))
   assert z2<=3
   if can not in orbit:orbit[can]=z2;counts[z2]+=1
   return
  i,k=pairs[t]
  for x in range(1+min(cap[t],rem[i],rem[k])):
   rem[i]-=x;rem[k]-=x
   if all(rem[u]<=sum(cap[e]for e in range(t+1,15)if u in pairs[e])for u in pts):h(seq+[x])
   rem[i]+=x;rem[k]+=x
 h([])
 return len(rows),len(orbit),dict(sorted(counts.items()))
for j,answer in [(0,(334,14,{0:5,1:3,2:4,3:2})),(1,(310,48,{0:7,1:18,2:17,3:6}))]:
 v=catalog(j);assert v==answer;print('PASS',j,v)
