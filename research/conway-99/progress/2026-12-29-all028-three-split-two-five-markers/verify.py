"""Finite signed orthogonal arrays with row multiplicity; no external data."""
from itertools import permutations
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
def canonical(a,n):
 return min(tuple(a[sum(((i>>j)&1)<<p[j] for j in range(n))^b]for i in range(1<<n))
            for p in permutations(range(n)) for b in range(1<<n))
def extend(a,n):
 # Occupancy of bit 1 in old cells. Its weight is 10; intersection with
 # each old bit-one column is 5; old columns keep their old margins.
 v=[0]*len(a)
 def gen(i,res):
  if any(t<0 or t>sum(a[j]for j in range(i,len(a)) if k==0 or j>>(k-1)&1) for k,t in enumerate(res)):return
  if i==len(a):
   yield tuple(x-y for x,y in zip(a,v))+tuple(v);return
  for t in range(a[i]+1):
   v[i]=t;yield from gen(i+1,[r-t if k==0 or i>>(k-1)&1 else r for k,r in enumerate(res)])
 yield from gen(0,[10]+[5]*n)
S={(10,10)}
for n in range(1,4):
 cols=[b for a in sorted(S)for b in extend(a,n)]
 if n<3:S={canonical(b,n+1)for b in cols}
assert len(cols)==48
with TemporaryDirectory()as td:
 out=Path(td)/'price'
 run(['c++','-std=c++17','-O2',str(Path(__file__).with_name('filter.cpp')),'-o',str(out)],check=True)
 s=run([str(out)],input='\n'.join(' '.join(map(str,b))for b in cols),text=True,capture_output=True,check=True).stdout.strip()
 print(s);assert s=='48 634432 8864 6528 0'
print('PASS: no four nonunit 028 splittings on W/L; uses mandatory Hamming-ball edges only.')
