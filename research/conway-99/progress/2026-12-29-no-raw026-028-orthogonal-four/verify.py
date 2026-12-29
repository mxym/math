from itertools import permutations
from pathlib import Path
from functools import lru_cache
def canon(a,n):
 return min(tuple(a[sum(((i>>j)&1)<<p[j] for j in range(n))^b]for i in range(1<<n))for p in permutations(range(n)) for b in range(1<<n))
def ext(a,n):
 v=[0]*len(a);h=sum(a)//2
 def gen(i,res):
  if any(t<0 or t>sum(a[j]for j in range(i,len(a)) if k==0 or j>>(k-1)&1) for k,t in enumerate(res)):return
  if i==len(a): yield tuple(x-y for x,y in zip(a,v))+tuple(v);return
  for t in range(a[i]+1):
   v[i]=t;yield from gen(i+1,[r-t if k==0 or i>>(k-1)&1 else r for k,r in enumerate(res)])
 yield from gen(0,[h]+[h//2]*n)

from subprocess import run
from tempfile import TemporaryDirectory
assert 44+116-112==48 and 4*11+4*2==52
with TemporaryDirectory() as td:
 exe=Path(td)/'filter'
 run(['c++','-std=c++17','-O2',str(Path(__file__).with_name('filter.cpp')),'-o',str(exe)],check=True)
 for L in (20,24):
  S={(L//2,L//2)}
  for n in range(1,4):
   cols=[b for a in sorted(S)for b in ext(a,n)]
   if n<3:S={canon(b,n+1)for b in cols}
  dat=''.join(' '.join(map(str,b))+'\n'for b in cols)
  for mode in ((2,3)if L==20 else(1,)):
   report=run([str(exe),str(mode)],input=dat,capture_output=True,text=True,check=True).stderr.strip()
   print(report);expected={1:'1 boards 146 3889144 1448 616 112 5744 0',2:'2 boards 48 634432 8864 3600 1344 0 0',3:'3 boards 48 634432 8864 3600 0 0 0'}
   assert report==expected[mode]
print('PASS: no four mutually real-orthogonal 018 splittings at any 028 if raw 026 is empty.')
