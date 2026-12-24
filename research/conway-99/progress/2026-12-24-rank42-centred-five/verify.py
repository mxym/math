from itertools import combinations
from collections import Counter

cols=[53,77,83,106,154,166,169,212]
rows=[sum(((c>>i)&1)<<j for j,c in enumerate(cols)) for i in range(8)]
ms=[]
for a in range(0,256,2):
 for b in range(256):
  if a.bit_count()!=4 or b.bit_count()!=4:continue
  e=sum((r&b).bit_count() for i,r in enumerate(rows) if a>>i&1)
  ds=[(r&(b if a>>i&1 else b^255)).bit_count() for i,r in enumerate(rows)]
  ds +=[(c&(a if b>>j&1 else a^255)).bit_count() for j,c in enumerate(cols)]
  if e>=11 and max(ds)<=3:ms.append((a|((b^255)<<8),e))
assert len(ms)==9 and Counter(e for _,e in ms)=={11:8,12:1}
ok=Counter()
for k in range(1,10):
 for t in combinations(ms,k):
  if any(abs(8-(a^b).bit_count())==6 for (a,_),(b,_) in combinations(t,2)):continue
  assert k<5 or any(e==12 for _,e in t)
  ok[k]+=1
assert ok=={1:9,2:28,3:36,4:18,5:2}
assert 2*2*4**3%7==4 and 6 not in {x*x%7 for x in range(7)}
print('PASS: nine actual candidate colours; independent-set counts',dict(ok))
