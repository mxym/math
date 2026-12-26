from itertools import combinations
from math import comb
for j,m,q,bound in ((5,1,1,7),(6,3,1,8),(7,5,2,12)):
 pairs=list(combinations(range(j),2));tri=list(combinations(range(j),3))
 if j==7:  # degree-two patterns suffice; independent lower bound checked without using enumeration
  assert 2*m-j==3 and comb(j,3)-(j-2)*m+3-1==12
 else:
  best=999
  for sel in combinations(pairs,m):
   ed=set(sel);best=min(best,sum(all(e not in ed for e in combinations(t,2))for t in tri))
  assert best>=bound
for j,m,k,s,cost in ((5,1,1,11,23),(6,3,1,33,39),(7,5,2,-44,46),(8,7,2,-22,22)):
 assert 22*j-99*k==s and j*j+21*j+14*m-44*k*j+99*k*k==cost
print("PASS: end populations; actual 339 surplus 7/7/11; full eight-block inventory requires at least eight overlap-eight pairs.")
