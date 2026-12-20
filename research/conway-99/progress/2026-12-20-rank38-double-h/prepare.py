from itertools import combinations,permutations
from pathlib import Path
import sys
import numpy as np
# Usage: python3 prepare.py ../rank38-wing18/
sys.path.insert(0,sys.argv[1])
from export import rows
t,G,W,P=next(r for r in rows() if len(r[2])==3)
assert t[:4]==['0','4','2','477']
X=[]
for r in combinations(range(18),3):
 if len(set(i//6 for i in r))<2 or not all(P[i,j] for i,j in combinations(r,2)):continue
 if any(2-int(i in r)-sum(G[i,j]for j in r)<0 for i in range(18)):continue
 X.append(r)
assert len(X)==612
def auto(p):
 for u in permutations(range(6)):
  H=[-1]*18;H[:6]=[6*p[0]+i for i in u]
  for j in [1,2]:
   for i in range(6):
    H[6*j+i]=next(k for k in range(6*p[j],6*p[j]+6) if G[H[6*(j-1)+i],k])
  if np.array_equal(G[np.ix_(H,H)],G):return H
assert all(auto(p) is not None for p in permutations(range(3)))
print(*(int(x)for row in W for x in row))
print(*(int(x)for row in P for x in row))
print(len(X))
for r in X:print(*r)
