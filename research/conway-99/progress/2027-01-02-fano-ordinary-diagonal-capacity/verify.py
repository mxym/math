from itertools import combinations, product
from collections import Counter
from math import comb
def real(i,j): return (j-i)%7 in (0,1,2,4)
H={(i,j) for i in range(7) for j in range(7,14) if not real(i,j)}
assert len(H)==21
quad=[((i,v),(j,u)) for i,j in combinations(range(7),2) for u,v in product(range(7,14),repeat=2) if (i,v) in H and (j,u) in H and real(i,u) and real(j,v)]
assert len(quad)==84 and all(sum(z in q for q in quad)==8 for z in H)
for x in range(14):
 assert sum(x in z for z in H)==3
for z in H:
 opp=[q[1] if q[0]==z else q[0] for q in quad if z in q]
 assert len(opp)==8 and sorted(Counter(i for e in opp for i in e).values())==[2]*8
for k in (1,2,3):
 assert all(comb(d,2)>=k*d-comb(k+1,2) for d in range(5))
sat=0
for mask in range(1<<14):
 pos={i for i in range(14) if mask>>i&1}
 sides=[{(i,j) for i,j in H if i in pos and j in pos},{(i,j) for i,j in H if i not in pos and j not in pos}]
 b=min(map(len,sides));assert b<=7
 if b==7:
  sat+=1;assert len(pos)==7 and [len(s) for s in sides]==[7,7]
  assert sorted(Counter(i for s in sides for e in s for i in e).values())==[1]*2+[2]*10+[3]*2
assert sat==168
print('PASS: 84 two-edge contacts, 21 slots, 16384 colorings, 168 seven-edge cuts; caps 7/10/4, three convex prices.')
