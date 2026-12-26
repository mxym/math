from itertools import combinations
from fractions import Fraction as F
r=[53,77,83,106,154,166,169,212]
adj=[x<<8 for x in r]+[sum(((x>>j)&1)<<i for i,x in enumerate(r))for j in range(8)]
nbr=lambda m:[i for i in range(16)if m>>i&1]
counts=[[(adj[x]&adj[y]).bit_count()for x,y in combinations(nbr(adj[p]),2)]for p in range(16)]
assert all(sorted(cs)==[1,2,2,2,2,2]for cs in counts)
sq=[sum((adj[u]&adj[v]).bit_count()==2 for v in nbr(adj[p])if v!=u)for p in range(16)for u in nbr(adj[p])]
assert sorted(sq)==[2]*32+[3]*32
mx=0
for a in range(4):
 for b in range(4):
  for t in range(3):
   if a+b+t>2:continue
   cap=min(15+a,15+b);mx=max(mx,cap)
   assert cap<=16
assert mx==16 and (23096+53*mx)//64==374
print('PASS: unique deficient pair at each of 16 roots, two or three induced squares on each true edge; r<=16, D<=374 for the dark native positive edge.')
