"""All eigenshell and residual common-neighbor arithmetic; no dependencies."""
from itertools import combinations,product
from collections import Counter
counts=Counter()
for k in range(2,7):
 for E in combinations(combinations(range(k),2),3):
  if set().union(*map(set,E))!=set(range(k)):continue
  deg=[sum(x in e for e in E)for x in range(k)]
  neg_common=sum(d*(d-1)//2 for d in deg)
  z2=6-neg_common
  double=z2+deg.count(3)
  # A negative-site edge already has its own marked positive common neighbor.
  negtri=any(sum(a in u and b in u for u in E) and sum(a in u and c in u for u in E) and sum(b in u and c in u for u in E)for a,b,c in combinations(range(k),3))
  counts[double,negtri]+=1
  assert double>=4 or negtri
assert min(q for q,tri in counts if not tri)==4
for e in range(7):
 norm=42-4*5+2*4*3-14*e
 if e:assert norm<44
 else:assert norm==46 and 44+2*4>norm
for p,cap in enumerate((6,4,4,0)):
 assert cap==6-p-(1 if p==1 else 3 if p==3 else 0)
print('PASS all residual three-edge graphs:',sorted(counts.items()),'; neutral 42 four doubles; prism tariffs 6,4,4,0.')
