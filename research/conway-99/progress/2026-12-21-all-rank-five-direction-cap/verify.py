from itertools import combinations,permutations
from collections import Counter
words=[w for w in range(32)if w.bit_count()%2==0]
def can(w):return w^63 if w&32 else w
def move(w,i):return can(w^((3<<i)if((w>>i)^(w>>(i+1)))&1 else 0))
gens=[[words.index(move(w,i))for w in words]for i in range(5)]+[[words.index(can(w^3))for w in words]]

from collections import deque
pool={sum(1<<i for i in c)for c in combinations(range(16),6)};out={}
while pool:
 p=min(pool);pool.remove(p);que=deque([p]);size=0
 while que:
  x=que.popleft();size+=1;inds=[i for i in range(16)if x>>i&1]
  for g in gens:
   y=sum(1<<g[i]for i in inds)
   if y in pool:pool.remove(y);que.append(y)
 out[tuple(w for i,w in enumerate(words)if p>>i&1)]=size
assert out=={(0,3,5,6,9,10):720,(3,5,6,9,10,12):120,(0,3,5,6,9,17):960,(0,3,5,6,10,17):2880,(0,5,6,9,10,17):2880,(3,5,9,12,17,18):240,(0,6,9,12,17,18):192,(0,15,17,18,20,24):16}
assert sum(out.values())==8008
if __name__=='__main__':
 import subprocess,sys
 from pathlib import Path
 print('All 8008 six-word sets covered, with no rank screen.',flush=True)
 for c in out:subprocess.run([sys.executable,str(Path(__file__).with_name('hexagon.py')),*map(str,c)],check=True)

