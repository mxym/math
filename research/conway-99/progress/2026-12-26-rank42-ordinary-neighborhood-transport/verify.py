from itertools import product,combinations_with_replacement,permutations
from collections import Counter
H=sorted(v for v in product(range(7),repeat=2)if sum(x*x for x in v)%7==6)
Z=sorted(v for v in product(range(7),repeat=2)if sum(x*x for x in v)%7==1)
def zero(X):return all(sum(t)%7==0 for t in zip(*X))
assert not any(zero(t)for t in combinations_with_replacement(H,3))
for z in Z:
 pairs=[(i,j)for i,j in combinations_with_replacement(H,2)if zero([i,j,z])]
 assert len(pairs)==1 and pairs[0][0]!=pairs[0][1]
real=[(H,[1,7,4,4,4,5,7,2],16),(H,[2,5,6,4,4,5,4,4],15),(H,[2,6,3,5,5,4,6,3],16),(H,[3,4,5,5,5,4,3,5],15)]
for hs,h,tar in real:
 n=dict(zip(hs,h));assert sum(h)==34
 assert sum(min(n[v],n[(-v[0]%7,-v[1]%7)])for v in n)==2*tar
for tau in (0,1):
 # put the one paired edge at 0,1 on each side, allowing arbitrary labels by permutations.
 needs=[tau,tau,0];sol=[]
 for a in product(range(2),repeat=9):
  R=[sum(a[3*i:3*i+3])for i in range(3)];C=[sum(a[i::3])for i in range(3)]
  if R==C==needs:sol.append(a)
 assert len(sol)==(2 if tau else 1)
print('PASS real two-cap and three-cap geometry; four root-pair caps 16,15,16,15')