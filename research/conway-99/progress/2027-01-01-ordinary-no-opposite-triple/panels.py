from itertools import permutations,combinations,product
from collections import Counter,defaultdict
import json
from pathlib import Path
from ordinary import A
V=range(16)
G=json.load(open('core18.json'));parts=json.load(open('coreparts2.json'));ids=lambda m:[i for i in range(9)if m>>i&1]
atlas=defaultdict(set)
def order_with_ties(items,tag):
 w=defaultdict(list)
 for a in items:w[tag(a)].append(a)
 return [sum(v,())for v in product(*(list(permutations(w[k])) for k in sorted(w)))]
for x in V:
 for y in V:
  if x//8==y//8 or A[x]>>y&1:continue
  P=[u for u in V if u//8==x//8 and u!=x and not (A[y]>>u&1)]
  N=[u for u in V if u//8==y//8 and u!=y and not (A[x]>>u&1)]
  for p in permutations(P):
   for n in permutations(N):
    m=tuple(sum((A[u]>>v&1)<<i for i,v in enumerate(n))for u in p)
    cap=tuple(2-(A[u]&A[v]).bit_count()for r in (p,n)for u,v in combinations(r,2))
    q=[u for u in V if A[x]>>u&1];r=[u for u in V if A[y]>>u&1]
    F=lambda u,L:sum((A[u]>>v&1)<<i for i,v in enumerate(L))
    deck=min((tuple(F(u,p)for u in qs),tuple(F(u,n)for u in rs),tuple(F(u,rs)for u in qs))for qs in order_with_ties(q,lambda u:F(u,p))for rs in order_with_ties(r,lambda u:F(u,n)))
    atlas[m].add((cap,deck))
def panels(rec):
 j=rec[0];blk=list(zip(rec[1::2],rec[2::2]));rows=G[j];cols=[sum(((rows[i]>>v)&1)<<i for i in range(9))for v in range(9)]
 L=[]
 for p,n in blk:
  plus=ids(p);neg=ids(n)
  m=tuple(sum((rows[u]>>v&1)<<i for i,v in enumerate(neg))for u in plus)
  need=tuple((rr[u]&rr[v]&~mask).bit_count()for vv,rr,mask in ((plus,rows,n),(neg,cols,p))for u,v in combinations(vv,2))
  L.append(sorted({k for c,k in atlas[m]if all(v<=h for v,h in zip(need,c))}))
 return L
