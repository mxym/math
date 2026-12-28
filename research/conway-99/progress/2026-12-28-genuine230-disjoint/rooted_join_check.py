#!/usr/bin/env python3
"""Check flags and certified per-field implications (counts do not count realized graphs)."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import argparse,json
p=argparse.ArgumentParser();p.add_argument('log',type=Path);p.add_argument('--reverse',type=Path);p.add_argument('--dump',type=Path);a=p.parse_args()
def read(k):return [tuple(map(int,r.split()))[:7] for r in k.read_text().splitlines()]
tab=read(a.log)
if a.reverse:assert tab==read(a.reverse)
pop=json.loads(Path(__file__).with_name('rooted_population.json').read_text())
base=[(j,i,*s) for j in range(3) for i,(_,_,z) in enumerate(pop[str(j)]) for s in z]
assert len(tab)==len(base)==386 and all(tuple(x[1:6])==b and x[0]==i and x[-1] in (0,1) for i,(x,b) in enumerate(zip(tab,base)))
out={}
for j in range(3):
 yes=[x for x in tab if x[1]==j and x[6]];rows={x[2] for x in yes};quota=Counter(x[5] for x in yes)
 assert (len(yes),len(rows))==[(162,42),(17,11),(4,1)][j]
 for _,_,r,u,v,b,_ in yes:
  n=pop[str(j)][r][0]
  if j==0:assert 2<=n[0]<=4
  if j==1 and b==0:assert n[0]==2
 out[str(j)]=[sorted([list(q[3:6]) for q in yes if q[2]==r]) for r in range(len(pop[str(j)]))]
 print('PASS',j,len(rows),len(yes),sorted(quota.items()))
if a.dump:a.dump.write_text(json.dumps(out,separators=(',',':'))+'\n')

