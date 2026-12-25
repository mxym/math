from itertools import permutations,combinations,product
from functools import lru_cache
from fractions import Fraction as F
from math import comb
from collections import Counter
N=5;P=list(combinations(range(N),2));idx={p:i for i,p in enumerate(P)};G=[tuple(idx[tuple(sorted((p[i],p[j])))]for i,j in P)for p in permutations(range(N))]
def bit(g,i):return g>>i&1
def perm(g,Q):return sum(bit(g,j)<<i for i,j in enumerate(Q))
@lru_cache(None)
def grams():
 seen=set();rs=[];stat=Counter();base=999
 for h in range(1<<10):
  if h.bit_count()<2 or h in seen:continue
  permH=[perm(h,p)for p in G];seen.update(permH);auto=[p for p,z in zip(G,permH)if z==h]
  D=[set()for i in range(N)]
  for k,(i,j)in enumerate(P):
   if bit(h,k):D[i].add(j);D[j].add(i)
  if any(len(D[i])>4 for i in range(N)) or any(j in D[i]and len(D[i]&D[j])>1 for i,j in P):continue
  orbs=set()
  for red in [0]+[1<<k for k,(i,j)in enumerate(P)if j not in D[i]and not(D[i]&D[j]) and max(len(D[i]),len(D[j]))<=3]:
   if red in orbs:continue
   orbs.update(perm(red,g)for g in auto);stab=[p for p in auto if perm(red,p)==red];B=100-2*h.bit_count()-3*red.bit_count();base=min(base,B)
   if B>93:continue
   free=[k for k in range(10)if not bit(h|red,k)]
   q0=[7 if bit(red,k)else 8 if bit(h,k) else 10 for k in range(10)]
   seenR=set()
   def rec(i,b,q):
    if i==len(free):
     r=tuple(q)
     if r in seenR:return
     seenR.update(tuple(r[j] for j in p)for p in stab)
     rs.append(r);stat[h.bit_count(),red.bit_count(),max(r)]+=1;return
    k=free[i]
    for t in (0,1,3,4):
     if t>b:continue
     q[k]=10+t;rec(i+1,b-t,q)
   rec(0,93-B,q0)
 return rs,stat,base
