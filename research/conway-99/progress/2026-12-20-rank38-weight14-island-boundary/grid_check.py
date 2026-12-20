from itertools import combinations
from collections import Counter
V=range(9)
def e(i,j): return i//3==j//3 or i%3==j%3
for h in [2,3]:
 c=Counter((sum(e(i,j) for i in s for j in t),sum(e(i,j) for i,j in combinations(s,2)),sum(e(i,j) for i,j in combinations(t,2))) for s in combinations(V,h) for t in combinations(set(V)-set(s),h))
 if h==3: assert min(x[0] for x in c)==2
 else: assert {k:v for k,v in c.items() if k[0]<=1}=={(0,1,1):18,(1,0,1):72,(1,1,0):72,(1,1,1):72}
print('3x3 rook-grid subset checks passed')
