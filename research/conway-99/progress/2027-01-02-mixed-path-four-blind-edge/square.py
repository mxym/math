"""The 20 ordinary squares have no independent four exceptional vertices."""
from collections import Counter
from itertools import combinations
rows=(43,86,89,101,149,172,178,202)
col=tuple(sum(1<<i for i,m in enumerate(rows) if m>>j&1) for j in range(8))
h=Counter()
for a,b in combinations(range(8),2):
 neg=rows[a]&rows[b]
 if neg.bit_count()!=2:continue
 pos=1<<a|1<<b
 U=[i for i in range(8) if not(pos>>i&1) and not(rows[i]&neg)]
 V=[j for j in range(8) if not(neg>>j&1) and not(col[j]&pos)]
 assert len(U)==len(V)==2
 h[sum(rows[i]>>j&1 for i in U for j in V)]+=1
assert h=={2:12,3:8}
print('PASS 20 squares; exceptional rectangles:',sorted(h.items()))
