"""Rank-38 entrance 018 present,026 absent. The 337 field is forced."""
from collections import Counter
from itertools import product
names='dlkgaucvw'
clauses=('ak','cu','lw','dgu','gku','glu','guw','kuw','acdg','acgl','adgw')
before=Counter();after=Counter();drop=[]
for t in product((0,1),repeat=9):
 P={s for s,b in zip(names,t) if b}
 if any(not P.intersection(cl) for cl in clauses):continue
 if P.issubset('lau') or P.issubset('auvw') or not P.intersection('gacvw'):continue
 if 'd' in P and 'u' not in P:continue
 if 'u' not in P and not set('agkc')<=P:continue
 if not P.intersection('dgkwc'):continue
 before[2+len(P)]+=1
 if not P.intersection('gacw'):drop.append(''.join(k for k in names if k in P));continue
 after[2+len(P)]+=1
assert sum(before.values())==135 and sum(after.values())==134 and drop==['dlkuv']
assert dict(sorted(after.items()))=={6:12,7:39,8:47,9:27,10:8,11:1}
print('At most',sum(after.values()),'formal assignments remain:',sorted(after.items()),'; newly excluded',drop)
