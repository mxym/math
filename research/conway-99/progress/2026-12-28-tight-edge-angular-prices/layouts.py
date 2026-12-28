from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
import sys,time
@lru_cache(None)
def shapes(m,r,x):
 pts=tuple(range(m));L=max(0,m-6);leave={(2*i,2*i+1)for i in range(L)};edges=list(combinations(pts,2));ix={q:i for i,q in enumerate(edges)};E=sum(1<<i for i,q in enumerate(edges)if q not in leave)
 tr=[(f,sum(1<<ix[p]for p in combinations(f,2)))for f in combinations(pts,3)];tr=[h for h in tr if h[1]&E==h[1]];stab=[]
 for pp in permutations(range(L)):
  for flips in product(range(2),repeat=L):
   for z in permutations(range(2*L,m)):
    stab.append(tuple(v for b,bb in zip(pp,flips)for v in [2*b+bb,2*b+1-bb])+z)
 ixE={i:q for q,i in ix.items()};trn={q:i for i,(q,g)in enumerate(tr)}
 G=[]
 for h in stab:
  G.append(([ix[tuple(sorted(h[i]for i in e))]for e in edges],[trn[tuple(sorted(h[i]for i in e))]for e,v in tr]))
 def rec(M,a,b,tw,tt):
  if M==0:
   assert not a and not b;yield (tw,tt);return
  low=M&-M;i=low.bit_length()-1
  if a:yield from rec(M^low,a-1,b,tw+(i,),tt)
  if b:
   for j,(t,w)in enumerate(tr):
    if w&low and w&M==w:yield from rec(M^w,a,b-1,tw,tt+(j,))
 raw=set((tuple(sorted(a)),tuple(sorted(b)))for a,b in rec(E,x,r-x,(),()));seen=set();out=[]
 for u,v in sorted(raw):
  if (u,v)in seen:continue
  O={(tuple(sorted(g1[i]for i in u)),tuple(sorted(g2[j]for j in v)))for g1,g2 in G};assert not seen&O and O<=raw;seen|=O;f=tuple(ixE[i]for i in u)+tuple(tr[j][0]for j in v);out.append((f,len(O)))
 assert seen==raw;return len(raw),out
