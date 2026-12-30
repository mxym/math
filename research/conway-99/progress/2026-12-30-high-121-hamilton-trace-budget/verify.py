from itertools import combinations
from math import comb
edges=list(combinations(range(5),2));ok=[]
for es in combinations(edges,4):
 if (0,1) in es:continue
 deg=[sum(i in e for e in es) for i in range(5)]
 if deg!=[1,1,2,2,2]:continue
 reach={0}
 for _ in range(5):
  for i,j in es:
   if i in reach or j in reach:reach.update([i,j])
 assert len(reach)==5 and all(not ((0,k) in es and (1,k) in es) for k in range(2,5))
 ok.append(es)
assert len(ok)==6
assert comb(21,2)-7*comb(6,2)+21==126
H=153
Nmax=(126*22-2*H)//6
assert Nmax==411 and 1182-2*Nmax==360 and 1182-Nmax==771
print("PASS 6 Hamilton paths; two slots per high, six per t3; n3<=411, n2-n0>=360")
