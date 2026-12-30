"""Rebuild nine half-colours, four-word zero sums, and the disjoint-axis obstruction."""
from itertools import combinations,combinations_with_replacement,product
from collections import Counter
from math import comb
# Ordinary C8 native support in its published canonical ordering.
r=[43,86,89,101,149,172,178,202]
G=[sum(1<<(j+8) for j,a in enumerate(r) if (a>>i)&1) for i in range(8)]+r
assert all(g.bit_count()==4 for g in G)
C={}
for a in range(256):
 if a.bit_count()!=4:continue
 for b in range(256):
  if b.bit_count()!=4:continue
  t=a|(b<<8)
  if t>(65535^t):continue
  h=[(g&(t if (t>>i)&1 else 65535^t)).bit_count() for i,g in enumerate(G)]
  e=sum(h[i] for i in range(8) if (a>>i)&1)
  if e<11 or 4 in h:continue
  c=(255^a)|(b<<8)
  C[c]=e
assert Counter(C.values())=={11:8,12:1}
V=[tuple(1-2*((c>>i)&1) for i in range(16)) for c in C]
assert len(V)==9 and all(a!=tuple(-x for x in b) for a,b in combinations(V,2))
n=0;ok=Counter()
for kk in combinations_with_replacement(range(9),4):
 for s0 in product((-1,1),repeat=3):
  s=(1,)+s0;n+=1
  if all(sum(v*V[t][i] for v,t in zip(s,kk))==0 for i in range(16)):
   ok[tuple(sorted(Counter(kk).values()))]+=1
assert n==8*comb(12,4) and ok=={(2,2):72,(4,):27}
print('nine actual half masks;',n,'signed multisets;',dict(sorted(ok.items())))
def total(v,x):return sum(v[y] for y in range(16) if (G[x]>>y)&1)
bad=Counter()
for a,b in combinations(V,2):
 for sign in (-1,1):
  g=tuple((u+sign*v)//2 for u,v in zip(a,b))
  h=tuple((u-sign*v)//2 for u,v in zip(a,b))
  assert all(abs(x)+abs(y)==1 for x,y in zip(g,h))
  k=sum(total(h if g[i] else g,i)!=0 for i in range(16))
  bad[k]+=1
assert bad=={4:32,8:40}
print('72 native signed choices; violated field equations per choice:',dict(sorted(bad.items())))
nn=[(a,b,c,d)for a,b,c,d in combinations_with_replacement(range(16,25,2),4)if 18 not in (a,b,c,d) and a+b+c+d==72]
assert nn==[(16,16,16,24),(16,16,20,20)]
print('PASS both possible four-axis profiles impossible; physical 018 boxes are linear.')
