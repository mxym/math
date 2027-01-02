from itertools import permutations,combinations,product
from collections import Counter
from pathlib import Path
P=Path.cwd()
F=[sum(1<<(7+(i+j)%7)for j in (0,1,2,4))for i in range(7)]
F+= [sum(1<<i for i in range(7)if F[i]>>j&1)for j in range(7,14)]
AU=[]
for g in permutations(range(7)):
 if g[0]:continue
 ns=[sum(1<<g[i] for i in range(7)if F[v]>>i&1)for v in range(7,14)]
 if set(ns)==set(F[7:]):AU.append(g+tuple(F.index(n)for n in ns))
def canon(c):
 return min(tuple(sorted((g[x],g[y],g[z])if y<14 else(g[x],14,14)for x,y,z in c))for g in AU)
ct=Counter();R=set()
for bb in permutations([j for j in range(7,14)if F[0]>>j&1],3):
 rs=[j for j in range(7,14)if not(F[0]>>j&1)]
 for qq in product(*(tuple(i for i in range(1,7)if F[i]>>r&1 and not(F[i]>>s&1))for r,s in zip(rs,bb))):
  for dup in range(1,7):
   d=Counter(range(1,7));d[dup]+=1;d.subtract(qq)
   if min(d.values())<0:continue
   c=[(q,r,s) for q,r,s in zip(qq,rs,bb)]+[(q,14,14)for q in d.elements()]
   assert len(c)==7
   u=canon(c);R.add(u);ct[u]+=1
ids=lambda p,m:(m&127).bit_length()-1
groups=set()
for s in open(P/'panels.txt'):
 n,p,m,*_=map(int,s.split(None,3)[:3]);q=ids(p,m);groups.add((q,14,14) if n==2 else(q,p.bit_length()-1,m.bit_length()-1))
gs=sorted(groups)
with open(P/'macro.in','w') as o:
 print(len(gs),len(R),file=o);[print(*g,file=o)for g in gs]
 for u in sorted(R):print(*(gs.index(g) for g in u),file=o)
print('macros',sum(ct.values()),len(R),Counter(ct.values()))

assert len(R)==38 and sum(ct.values())==912 and set(ct.values())=={24} and len(gs)==30
