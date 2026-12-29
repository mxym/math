from itertools import product,combinations
from collections import Counter
from math import comb
words=range(8)
counts=Counter()
for b in range(8):
 w=[b if i.bit_count()%2==0 else 7-b for i in words]
 for j,k in combinations(range(3),2):
  assert list(Counter({(x,y):sum(w[i]for i in words if i>>j&1==x and i>>k&1==y) for x,y in product(range(2),repeat=2)}).values())==[7]*4
 if max(w)>4:continue
 for p in product(*(range(max(0,v-2),min(2,v)+1)for v in w)):
  if sum(p)!=14:continue
  n=[x-y for x,y in zip(w,p)]
  assert all(1<=v<=2 for v in (*p,*n))
  for row in(p,n):
   a,c=[i for i in words if row[i]==1]
   assert (a^c).bit_count()==2
   weights=[sum(row[i]for i in words if i>>j&1)for j in range(3)]
   assert sum(t!=7 for t in weights)==1 and set(weights)<={6,7,8}
  assert sum(x*y for x,y in zip(p,n))==24
  counts[b]+=1
assert counts=={3:6,4:6}
assert not [a for a in product(range(2),repeat=4) if all(sum(a[i]for i in t)==1 for t in combinations(range(4),3))]
assert 40+3*23+6*2-2*3*14==37 and 33+3*2==39
assert 40+2*23-2*2-2*28==26 and 26+23-28==21
assert [max(j-3 for j in range(7)),max(comb(j,2)-j for j in range(7)),max(comb(j,2)-3 for j in range(7))]==[3,9,12]
print('PASS: 2 three-bit profiles; 12 signed shore assignments; 24 within-cell edges; zero four-column imbalance patterns; nonunit inventory excess 63/189/252 per Fano.')
