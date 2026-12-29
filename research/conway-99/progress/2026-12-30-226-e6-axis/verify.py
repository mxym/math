from itertools import combinations_with_replacement,product
from math import comb
def norm(s,e):return 2*s*s-47*s+362-14*e
assert [(s,e,norm(s,e))for s,e in ((15,6),(16,7),(16,8),(18,10),(19,11))]==[(15,6,23),(16,7,24),(16,8,10),(18,10,24),(19,11,37)]
cnt=0
for j in (0,1):
 for row in combinations_with_replacement(range(8),9):
  if sum(row)!=7-j:continue
  d=row.count(0)
  assert d==2+j+sum(max(0,k-1)for k in row)
  if d<4:
   assert (d,j,2+row.count(1)) in ((2,0,9),(3,0,7),(3,1,8))
  cnt+=1
for d in (2,3):
 for j,jj in product(range(2),repeat=2):
  if d==2 and (j or jj):continue
  W=int(min(j,jj)==0)
  n1=21-3*d-W
  kk=lambda a:(9 if d==2 else 7+a)
  assert kk(j)+kk(jj)-n1 >15-d-9-1
for i in range(8):
 assert comb(i-1,2)>=i-2 if i>=3 else True
print('PASS',cnt,'complete low-height rows, all remaining paired capacity cases and five top shell values.')
