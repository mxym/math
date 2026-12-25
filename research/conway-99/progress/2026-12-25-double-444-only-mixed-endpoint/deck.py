from itertools import permutations,product
from collections import Counter
def decks():
 b=[53,77,83,106,154,166,169,212];bt=[sum(((m>>j)&1)<<i for i,m in enumerate(b))for j in range(8)]
 A=[m<<8 for m in b]+bt; allr=set()
 for flip in (False,True):
  rows=range(8,16)if flip else range(8);cols=range(8)if flip else range(8,16)
  for pp in permutations(rows,2):
   hp=tuple(c for c in cols if all(A[c]>>p&1 for p in pp))
   if len(hp)!=2:continue
   rr=[c for c in cols if not any(A[c]>>p&1 for p in pp)]
   for r in permutations(rr):
    hr=tuple(c for c in rows if all(A[c]>>p&1 for p in r))
    bins=[hp,hr]+[tuple(c for c in cols if c not in hp and A[c]>>p&1)for p in pp]+[tuple(c for c in rows if c not in hr and A[c]>>q&1)for q in r]
    for per in product(*[tuple(permutations(t))for t in bins]):
     order=pp+r+sum(per,())
     mat=tuple(sum(1<<j for j,y in enumerate(order)if A[x]>>y&1)for x in order)
     allr.add(mat)
 return sorted(allr)
def names(V,F,S):
 pp=sorted(v for v in S if v<4);rr=sorted(v for v in S if v>=4)
 g=lambda w: tuple(t+8 for t,ends in enumerate(V)if set(ends)==set(w))
 bins=[g(pp),g(rr)]+[tuple(t+8 for t,ends in enumerate(V)if F[t+8] and p in ends and len(S&set(ends))==1)for p in pp+rr]
 assert all(len(t)==2 for t in bins)
 return pp+rr+list(sum(bins,()))
if __name__=='__main__':
 L=decks();print(len(L))
