from itertools import combinations, combinations_with_replacement
from collections import Counter
assert 12*0-4+2*11==18 and 18-4*4==2
D=set()
for W_ in combinations(range(14),8):
 W=set(W_)
 cross=[(i,i+1) for i in range(0,14,2) if len({i,i+1}&W)==1]
 if len(cross)<=1:
  assert len(cross)==0
  D.add((sum(i in W and i+1 in W for i in range(0,14,2)),sum(i not in W and i+1 not in W for i in range(0,14,2))))
assert D=={(4,3)}
edges=set(combinations(range(4),2)); boards=[]
for subset in combinations(sorted(edges),5):
 missing=(edges-set(subset)).pop()
 for sing in combinations_with_replacement(range(4),2):
  cnt=Counter(sing)
  for edge in subset: cnt.update(edge)
  if list(sorted(cnt.values()))!=[3]*4:continue
  assert sing==missing
  boards.append(sing)
assert len(boards)==6 and set(boards)==edges
assert {len(set(x)&set(y)) for x in boards for y in boards}=={0,1,2}
assert 2*3+5*2==16
print("PASS: 3003 neighbor masks; no signed common neighbor; 4+3 complete mate edges; six punctured-K4 patterns per shore and three relative types.")
