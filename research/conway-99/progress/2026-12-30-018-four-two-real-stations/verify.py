"""No floating arithmetic, LP, graph-library isomorphism, node budgets, or unproved exclusions."""
from pathlib import Path
import runpy,sys,hashlib
from collections import Counter
root=Path(__file__).resolve().parent
assert hashlib.sha256((root/'cores.json').read_bytes()).hexdigest()=='1725f9d37c8befe2ac0491aee1aeb5f8f485ded0084ec0f00b1df6764140dd0d'
z=runpy.run_path(str(root/'model.py'))
K=z['K'];assert len(z['CORES'])==26 and len(z['dic'])==13670 and len(z['cnt'])==3698
threshold=121; totals=[0]*5
for ci in range(26):
 leaves,n=z['highsets'](ci,threshold);groups=z['group'](ci,leaves)if leaves else {}
 hist=[]; assert sum(map(len,groups.values()))==len(leaves)
 for representative,members in groups.items():
  d,h=z['tryone'](ci,representative);hist.append((len(members),d,h));assert d<threshold
 print(ci,n,len(leaves),len(groups),sorted(hist),flush=True)
 totals=[a+b for a,b in zip(totals,[len(K[ci]),len({d for d,h in K[ci]}),n,len(leaves),len(groups)])]
assert totals==[13670,3698,5344335,4075,73]
print('PASS threshold',threshold,'endpoints per line at most',threshold-1,'counts',totals)
