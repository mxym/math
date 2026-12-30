from itertools import combinations,permutations,product
from math import comb
def bins(g):
 yield from (tuple(b for b in range(len(g)) if g[b]==d) for d in sorted(set(g)))
def small(n,mb):
 es=list(combinations(range(n),2));seen=set()
 for b in range(mb+1):
  for ind in combinations(range(len(es)),b):
   A=[0]*n
   for z in ind:i,j=es[z];A[i]|=1<<j;A[j]|=1<<i
   dg=[a.bit_count()for a in A]
   if dg!=sorted(dg):continue
   E=tuple(es[i]for i in ind)
   if E in seen:continue
   for qs in product(*(permutations(k)for k in bins(dg))):
    p=sum(qs,());seen.add(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in E)))
   yield A,E
def det(a):
 a=[list(r) for r in a];t=1;n=len(a)
 for i in range(n):
  s=next((j for j in range(i,n) if a[j][i]%7),None)
  if s is None:return 0
  if i!=s:a[i],a[s]=a[s],a[i];t=-t
  t=t*a[i][i]%7
  for j in range(i+1,n):
   c=a[j][i]*pow(a[i][i],-1,7)%7
   a[j][i:]=[(x-c*y)%7 for x,y in zip(a[j][i:],a[i][i:])]
 return t%7
