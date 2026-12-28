from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import product
from collections import Counter
import sys,subprocess,os,hashlib
D=Path(__file__).resolve().parent
with TemporaryDirectory() as tmp:
 t=Path(tmp)
 with (t/'w').open('wb') as out:
  g=subprocess.run([sys.executable,'-IBu',D/'generate.py'],stdout=out,stderr=subprocess.PIPE,check=True)
 print(g.stderr.decode().strip(),flush=True)
 assert g.stderr.decode().strip()=='words 4882432 orbitcount 62236 types [(0, 3256), (1, 1780), (2, 3152), (3, 5264), (4, 8188), (5, 40596)]'
 rows=(t/'w').read_text().splitlines()
 assert len(rows)==40+1+62236
 tt=[list(map(int,row.split()))[:16] for row in rows[1:41]]
 buckets=[[] for k in range(6)]
 for ix in map(int,rows[41:]):
  u=ix;deck=[]
  for _ in range(5): deck.append(u%40);u//=40
  deck.reverse();assert not u
  sides=[(tt[n][4]>>5&1,tt[n][6]>>7&1) for n in deck];assert all(sides[i][0]==sides[(i+1)%5][1]for i in range(5))
  buckets[sum(x for x,y in sides)].append(ix)
 assert list(map(len,buckets))==[3256,1780,3152,5264,8188,40596]
 for a in tt:
  for s in [0,1]:
   shore=[0,1,4,7,12,13,14,15] if s==0 else [2,3,5,6,8,9,10,11]
   from itertools import combinations
   assert all(any((a[i]&a[j]).bit_count()==2 for i,j in combinations(tr,2))for tr in combinations(shore,3))
 # Count flagged template choices without symmetry reduction independently for each edge mask.
 ct=Counter((a[4]>>5&1,a[6]>>7&1)for a in tt)
 from math import prod
 nword=sum(prod(ct[m[i],m[i-1]]for i in range(5))for m in product((0,1),repeat=5))
 assert nword==4882432
 subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',D/'solve.cpp','-o',t/'solve'],check=True)
 head='\n'.join(rows[:41])+'\n'
 for n,jobs in enumerate(buckets):
  dat=(head+'\n'.join(map(str,jobs))+'\n').encode()
  for reverse in (False,True):
   q=subprocess.run([t/'solve']+(['reverse']if reverse else []),input=dat,stdout=subprocess.PIPE,check=True);line=q.stdout.decode().strip()
   h,nodes,dep=(1775,18043,35)if n==5 else(0,0,0)
   assert line==f'templates=40 orbits={len(jobs)} after_propagation={h} search_nodes={nodes} maximum_depth={dep} open=0',line
   print(n,'reverse'if reverse else'forward',line,flush=True)
 print('PASS universal mixed fivefold ordinary square: 32 flags; all 62236 orbit representatives closed.')
