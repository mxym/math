from itertools import product
from collections import Counter
units=[(j,t,18+t-j) for j,t in product(range(7,20),[1,2]) if 18+t-j>=7]
assert len(units)==13
assert {(j,t,m) for j,t,m in units if j not in {7,8,9,13}}=={(10,1,9),(10,2,10),(11,1,8),(11,2,9),(12,1,7),(12,2,8)}
nu=[(s,o,(50-s)//2-6+o) for s,o in product(range(26,54,2),(1,2)) if (50-s)//2-6+o>=7]
assert nu==[(26,1,7),(26,2,8),(28,2,7)]
assert all((0 if s==26 else 2)+2*(m-7)<=2 for s,o,m in nu)
# x,y are adjacent and heights 2, with one internal negative edge.
profiles=[(x,y) for x,y in product(range(3),repeat=2) if max(3-x,3-y)<=2 and not 3-x==3-y==2 and (x,y)!=(2,2)]
assert profiles==[(1,2),(2,1)]
assert [d*18 for d in (141,158)]==[2538,2844]
print('PASS: 13 unit bins; three nonunit six-common-positive bins; unit 020 terminal degrees (1,2)/(2,1); caps 2538/2844')