from itertools import combinations,product
from math import comb
from collections import defaultdict,Counter
# Positive-shore midpoint costs, q>=0 labels; for these local ranges only.
neutral={0,22,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60}
for F in (0,1):
 sizes=neutral|({14}if F else set())
 tab={}
 for e in (0,1,2):
  z=60-14*e
  pts=sorted((a,z-a)for a in sizes if a<=z-a and z-a in sizes and a>0)
  tab[e]=pts
 print('same four P, F=',F,tab)
 assert tab[1]==([(14,32)]if F else []) and not tab[2]
# Mixed 3/4 positive payments. Missing all raw127 (018/226 absent), true226/228.
assert 50+60-2*(7*4+8)==38<2*21
assert 50+60-2*(7*3+8)==52
assert [(i,52-i)for i in (23,25,29)if i<=52-i and 52-i in(23,25,29)]==[(23,29)]
assert 52+60-14*4==56
assert [(i,56-i)for i in (22,30,32,34)if i<=56-i and 56-i in(22,30,32,34)]==[(22,34)]
# Two-field residual when source u differs at just fourth t; u_t=0 would force two short nonzero charges.
assert 32+14==46 and 32+28==60
assert [(a,60-a)for a in range(28,31,2)if a-5 in(23,25,29)and 60-a-5 in(23,25,29)]==[(30,30)]
# All labelled graphs with at most four edges; trivial isolated padding to 13 sites.
edges=list(combinations(range(8),2));limits={};maxW={};freq=Counter()
for e in range(5):
 for seq in combinations(edges,e):
  g=[set(t)for t in seq];deg=Counter(i for w in seq for i in w);ww=sum(comb(k,2)for k in deg.values())
  k=0
  for a,b in combinations(g,2):
   if a&b:continue
   pins=a|b
   if all(c==a or c==b or len(c&pins)==1 for c in g):k+=1
  limits[e,ww]=max(limits.get((e,ww),0),k);freq[e]+=1
  assert k<=comb(e,2)-ww
  if e>2:assert k<=2*ww
assert sum(freq.values())==sum(comb(28,e)for e in range(5))
print('026 physical receipts by positive e,W:',sorted(limits.items()))
assert tuple(max(limits[e,w]for ee,w in limits if ee==e)for e in range(5))==(0,0,1,2,4)
assert all(limits[e,0]==0 for e in (3,4))
assert comb(99,3)-99*(comb(14,2)-7)-231==148302
assert 4*45240-148302==32658
print('PASS',sum(freq.values()),'labeled padded hosts, 32658 minimal surplus')
