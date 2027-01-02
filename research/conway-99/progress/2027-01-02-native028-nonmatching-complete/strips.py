# 5 edges on both shores, exactly one P3 each and a single degree-one hole each.
from itertools import combinations_with_replacement as cwr, product,combinations
from collections import Counter,defaultdict
P=((0,1),(1,2))
E=P+((3,4),(5,6),(7,8))
L=[1,3,4,1,3,1,1,0]
def cells(a,b):
 return [(x&3).bit_count()+(y&3).bit_count() for x,y in [(a,b)]]+[(a&6).bit_count()+(b&6).bit_count()]
def actual(m):
 # centers x0 is central, x2 peripheral. m the nine opposite hit masks for the P3.
 if any(m.count(i)>L[i] for i in range(7)) or 0 not in m:return
 r=m.index(0)
 def edges(j,k):return [t for t,(a,b) in enumerate(E) if sorted((m[a],m[b]))==sorted((j,k))]
 if not edges(1,1) or not edges(4,4) or not edges(0,1) or edges(0,4):return
 # G_x1 etc have literal selected zero edges, requiring exactly one (already cap uniqueness)
 if any(len(edges(*ij))!=1 for ij in [(1,1),(4,4),(0,1)]):return
 carry=[cells(m[a],m[b]) for a,b in E]
 if any(max(c)>2 for c in carry):return
 if sum(c[0]==0 for c in carry)!=1 or sum(c[1]==0 for c in carry)!=2:return
 J=6-sum((x>>1)&1 for x in m)
 if J>5 or J<0:return
 # Pairwise old roots cannot have excess common neighbours (two ends in either shore).
 # Build 3+9 adjacency for this strip.
 g=[0]*12
 def edge(a,b):g[a]|=1<<b;g[b]|=1<<a
 for a,b in P:edge(a,b)
 for a,b in E:edge(3+a,3+b)
 for i,x in enumerate(m):
  for j in range(3):
   if x>>j&1:edge(3+i,j)
 for a,b in combinations(range(12),2):
  if (g[a]&g[b]).bit_count()>2-(g[a]>>b&1):return
 return carry,J,m
def strip():
 pairs=[]
 for x,y in cwr(range(7),2):
  if max(cells(x,y))<=2:pairs.append((x,y))
 DI=defaultdict(list)
 for core in product(range(7),repeat=3):
  if any(core.count(i)>L[i] for i in range(7)):continue
  if max(sum([cells(core[a],core[b]) for a,b in P],[]))>2:continue
  for A,B,C in cwr(pairs,3):
   z=actual(core+A+B+C)
   if z:DI[core].append(z)
 return DI
def trans(C):return tuple(sum(((x>>i)&1)<<j for j,x in enumerate(C)) for i in range(3))
def double(DI):
 plans=[]
 for C,L0 in DI.items():
  for a,b in product(L0,DI.get(trans(C),[])):
   assert C==a[2][:3]
   l=C[1]>>1&1
   ca,ja,ma=a;cb,jb,mb=b
   known=sum(x==1 for row in ca+cb[2:] for x in row)
   iupper=ja+jb-6-l-known
   if iupper<0:continue
   opts=[]
   for i in range(iupper+1):
    delta=ja+jb-6-l-i
    v2=14*(4-delta)
    if v2<0 or v2==14:continue
    # cost 28 is unit; cost0 vanishes
    if v2<=28 and max(5-ja+l,5-jb+l)>(v2>0):continue
    opts.append((i,delta))
   if opts:plans.append((a,b,opts))
 return plans
