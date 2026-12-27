from itertools import product,permutations,combinations
from math import comb
assert 27*(14-6)==216 and 27*(12+2*27-6-6*6)==648 and 648-6*216+9*72==0
ar=[]
for a in product(range(2),repeat=9):
 if sum(a)==3 and all(a[3*r+c]-a[3*r]-a[c]+a[0]==0 for r,c in product(range(3),repeat=2)):ar.append(a)
assert len(ar)==6
for a in ar:
 cell=[divmod(i,3)for i,v in enumerate(a) if v]
 assert len(set(x for x,y in cell))==1 or len(set(y for x,y in cell))==1
faces=list(product(range(3),repeat=2));grids=set()
for (r,i),(s,j) in combinations(faces,2):
 if r==s or i==j:continue
 cap=[(t,k)for t,k in faces if t not in (r,s) and k not in (i,j)]
 assert len(cap)==1;grids.add(tuple(sorted(((r,i),(s,j),cap[0]))))
assert len(grids)==6
for i,j in combinations(range(3),2):
 k=3-i-j
 assert tuple(sorted(((0,i),(1,j),(2,k)))) in grids and tuple(sorted(((0,j),(1,i),(2,k)))) in grids
print('PASS: 6 binary additive rows/columns, six transverse grids, all three representation pairs admissible')
