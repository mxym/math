from itertools import combinations,permutations,product
from collections import Counter,defaultdict
import sys
L=(1,3,4,1,3,1,1,0)
def layout(e,p):
 P=[(3*i+j,3*i+j+1) for i in range(p) for j in range(2)]
 return P+[(3*p+2*i,3*p+2*i+1) for i in range(e-2*p)]
def check(g):
 return all((g[a]&g[b]).bit_count()<=2-((g[a]>>b)&1) for a,b in combinations(range(len(g)),2))
def graph(n0,n1,edges1,edges2,m):
 g=[0]*(n0+n1)
 def add(a,b):g[a]|=1<<b;g[b]|=1<<a
 for i,j in edges1:add(i,j)
 for i,j in edges2:add(i+n0,j+n0)
 for j,row in enumerate(m):
  for i in range(n0):
   if row>>i&1:add(i,n0+j)
 return g
def strips(e,p):
 E=layout(e,p);n=2*e-p;P=layout(2,1)
 D={}
 for a,b,c in permutations(E,3):
  if len(set(a+b+c))!=6:continue
  for r,s in [c,c[::-1]]:
   m=[-1]*n
   for i in a:m[i]=1
   for i in b:m[i]=4
   m[r]=0;m[s]=1
   rem=[k for k in range(n) if m[k]<0]
   for t in product((2,3,4,5,6),repeat=len(rem)): # already used three mask1 and one mask0
    for i,j in zip(rem,t):m[i]=j
    if any(m.count(k)>L[k] for k in set(t)):continue
    edges=[tuple(sorted((m[i],m[j]))) for i,j in E]
    if any(edges.count(x)!=1 for x in [(1,1),(4,4),(0,1)]) or (0,4) in edges:continue
    size=[[(m[i]&edge).bit_count()+(m[j]&edge).bit_count() for i,j in E] for edge in (3,6)]
    if any(max(w)>2 or w.count(0)!=idx+1 for idx,w in enumerate(size)):continue
    if not check(graph(3,n,P,E,m)):continue
    D[tuple(m)]=int((1,2) in edges)+int((2,4) in edges)
 return D
def tr(s):return tuple(sum(((x>>i)&1)<<j for j,x in enumerate(s)) for i in range(3))
