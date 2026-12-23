from itertools import combinations, permutations, product
from collections import Counter
B=[53,77,83,106,154,166,169,212]
def tab():
 N=[set() for i in range(16)]
 for j,m in enumerate(B,8):
  for i in range(8):
   if m>>i&1:N[i].add(j);N[j].add(i)
 return N
N=tab()
from collections import Counter
for I,J in ((range(8),range(8,16)),(range(8,16),range(8))):
 S=[(P,Q)for P in combinations(I,2)for Q in combinations(J,2)if set(Q)<=N[P[0]]&N[P[1]]]
 Z=[(P,Q)for P,Q in combinations(S,2)if not(set(P[0]+P[1])&set(Q[0]+Q[1]))and not any(y in N[x]for x in P[0]+P[1]for y in Q[0]+Q[1])]
 def leaves(a,b):return [tuple(p)for p in combinations(N[a]-N[b],2)if N[p[0]]&N[p[1]]=={a}]
 C=Counter((len(leaves(a,b)),len(leaves(b,a)))for a,b in permutations(J,2))
 print(len(S),len(Z),sorted(C.items()))
 assert(len(S),len(Z))==(20,0) and sum(C.values())==56 and all(not a or not b for a,b in C)
print('PASS both shore orientations; no six- or eight-site orthogonal intersection.')
