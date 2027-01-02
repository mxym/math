from itertools import combinations_with_replacement as cwr,combinations,product
from collections import Counter
from importlib import import_module
from strips import m
def gen(e):
 E=tuple((2*i,2*i+1) for i in range(e))
 f0=((1,1),(4,4),(0,1))
 for other in cwr(list(cwr(range(7),2)),e-3):
  pairs=f0+other;masks=sum(pairs,())
  if any(masks.count(i)>m.L[i] for i in range(7)):continue
  cs=[m.cells(*p) for p in pairs]
  if any(max(x)>2 for x in cs) or sum(x[0]==0 for x in cs)!=1 or sum(x[1]==0 for x in cs)!=2:continue
  if any(sum((x[0]&x[1])>>u&1 for x in pairs)>1 for u in range(3)):continue
  adj=[0]*(3+2*e)
  def edge(i,j):adj[i]|=1<<j;adj[j]|=1<<i
  for u,v in m.P:edge(u,v)
  for u,v in E:edge(3+u,3+v)
  for j,z in enumerate(masks):
   for i in range(3):
    if z>>i&1:edge(i,3+j)
  if any((adj[i]&adj[j]).bit_count()>2-(adj[i]>>j&1) for i,j in combinations(range(3+2*e),2)):continue
  j=6-sum(x&2!=0 for x in masks)
  if j>14-2*e or j<0:continue
  d=1 if e==4 else 2
  maxC=2*(e**2-2*e+d)
  for res in range(15):
   C=18*e-54+res-j
   delta=maxC-C
   if delta<sum(x==1 for c in cs for x in c):continue
   n=14*(C-2*e**2+4*e+1)
   if n<0 or n==14 or (n in (0,28) and abs(10-e-j)>(n>0)):continue
   if 3*j-res>4*e-6:continue
   # all positive path roots on a given marked z, compare with other old roots in its shore
   yield pairs,j,res,delta
