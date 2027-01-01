from itertools import combinations,permutations,product
from functools import lru_cache
from collections import defaultdict,Counter
from pathlib import Path
import sys
@lru_cache(None)
def geom():
 sq=[];V=range(14);E=range(7);H=range(7,14)
 def adj(i,j):return (i<7)!=(j<7) and ((i%7+1)&(j%7+1)).bit_count()%2
 for a,b in product(combinations(E,2),combinations(H,2)):
  if all(adj(i,j)for i,j in product(a,b)):
   s=set(a+b);bs=[{i,j}for i,j in product(E,H)if not {i,j}&s and not any(adj(v,w)for v in (i,j)for w in s|{i,j})];assert len(bs)==1;sq.append((s,bs[0]))
 def arrow(i,j):
  s,w=sq[i];t,b=sq[j]
  if len(s&t)>1:return []
  return [(g,r)for g in (1,-1)for r in (1,-1)if(not s&t or g>0)and all((1 if p<7 else -1)==r for p in s&(t|b))and all((1 if p<7 else -1)==g*r for p in t&(s|w))]
 ar={(i,j):arrow(i,j)for i,j in permutations(range(21),2)}
 out=defaultdict(set)
 for k in (2,3,4):
  pairs=list(combinations(range(k),2))
  for d in permutations(range(21),k):
   for T in product(*(ar[d[i],d[j]] for i,j in pairs)):
    sig,rs=zip(*T);out[sig].add(rs)
 return dict(out)
def local(M):
 V=range(len(M));G=geom()
 for i in V:
  col=[j for j in V if abs(M[i][j])==4]
  if len(col)<2:continue
  q=list(combinations(col,2));e=[1 if M[i][k]>=0 else -1 for k in V]
  sig=tuple(M[j][k]*e[j]*e[k]for j,k in q);T=G.get(sig,())
  z=[sum((r*e[j]>0)<<l for l,(r,(j,k))in enumerate(zip(rs,q)))for rs in T]
  yield q,sorted(set(z))
