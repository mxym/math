#!/usr/bin/env python3
"""Exact Boolean postprocessing of published actual-field necessities."""
from collections import Counter
from itertools import product, combinations
names='dlkgaucvw'
clauses=('ak','cu','lw','dgu','gku','glu','guw','kuw','acdg','acgl','adgw')
stage=Counter()
hist=Counter();six=[]
for flags in product((0,1),repeat=len(names)):
 P=frozenset(k for k,f in zip(names,flags)if f)
 if not all(P.intersection(c)for c in clauses):stage['eleven clauses']+=1;continue
 if P<=frozenset('lau'):stage['L']+=1;continue
 if P<=frozenset('auvw'):stage['W or W+228']+=1;continue
 if not P.intersection('gacvw'):stage['Mantel']+=1;continue
 if 'd' in P and 'u' not in P:stage['016 injection']+=1;continue
 hist[2+len(P)]+=1
 if len(P)==4:six.append(''.join(c for c in names if c in P))
assert stage=={'eleven clauses':342,'L':1,'W or W+228':2,'Mantel':1,'016 injection':20}
# Exactly 018 and 337 are required; 026 is counted in the type list but absent.
by_present=dict(sorted(hist.items()))
assert by_present=={6:16,7:45,8:49,9:27,10:8,11:1}
assert sum(by_present.values())+sum(stage.values())==2**9==512
assert len(six)==16 and sum(hist.values())==146
print('Excluded by stage:',dict(stage))
print('At most',sum(hist.values()),'not excluded, by number of present fields:',by_present)
print('Six-marker remaining optional sets:',' '.join(sorted(six)))
