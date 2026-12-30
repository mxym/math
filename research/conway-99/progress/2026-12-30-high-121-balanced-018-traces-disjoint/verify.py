from itertools import product
from math import comb
assert [e for e in range(16) if 21+4*e<=30-e]==[0,1]
base=([(-1,3)],[(3,1),(4,2)],[(-1,2),(0,4)],[(2,6)],[(0,2)])
rows=[sum(n*v*(v-1) for v,n in block) for block in base]
assert rows==[6,30,4,12,0]
assert sum(sum(n for v,n in block) for block in base)==20
lo=-3;hi=6
D={0:0}
for _ in range(11):
 Q={}
 for s,c in D.items():
  for v in range(lo,hi+1):
   Q[s+v]=min(Q.get(s+v,10**8),c+v*(v-1))
 D=Q
rsum=6*2-5*2-7-6-4
assert (rsum,D[rsum])==(-15,38)
assert sum(rows)+D[rsum]==90>88==12*9+4+2*3**2-14*3
assert comb(22,3)-77*comb(4,3)==1232
print("PASS positive edges at most one; known rows 6+30+4+12+0, eleven-site cost >=38; 90>88; nonconcurrent triple budget 1232")
