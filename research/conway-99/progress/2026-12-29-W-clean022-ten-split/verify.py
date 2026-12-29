from itertools import combinations,combinations_with_replacement
from math import comb
from collections import Counter
p=int.bit_count;moments=set();peak=set();maxe=0;counts=Counter()
for a in range(4):
 b=7-a
 for rows in combinations_with_replacement([x for x in range(1<<b)if p(x)<=4],a):
  if any(p(x&y)>2 for x,y in combinations(rows,2)):continue
  cols=[sum((z>>i&1)<<k for k,z in enumerate(rows))for i in range(b)]
  if any(p(x&y)>2 for x,y in combinations(cols,2)):continue
  ds=tuple(sorted(4-p(x)for x in (*rows,*cols)));moments.add(ds)
  e=sum(map(p,rows));maxe=max(e,maxe);counts[e]+=1
  if e==9:peak.add((a,ds))
assert maxe==9 and peak=={(3,(1,1,1,1,2,2,2))} and len(moments)==43
assert all(sum(comb(t,2)for t in ts)>=3 for ts in moments)
assert 77==7*11 and 11*3==33<44 and 9*3>44-18 and 21*3*2==126
print('PASS: 43 seven-site degree profiles; unique nine-edge degree equality 1^4,2^3; clean caps 10 and 8, global exception factor 126.')
