"""Exact scalar H+B / two-dimensional binary annihilator replay. Uses the previous H+B inputs."""
from pathlib import Path
import subprocess,sys,hashlib
def cmd(*a,out=None):
 if out is None:subprocess.run(a,check=True)
 else:
  with open(out,'w')as g:subprocess.run(a,check=True,stdout=g)
def rows(p):return [tuple(map(int,l.split()))for l in Path(p).read_text().splitlines()]
cmd(sys.executable,'binary_planes.py')
P=rows('binary-planes.txt')[1:];planes={v[0]for v in P if v[1]==2};assert len(planes)==44
if not Path('real-11.bin').exists()or not Path('pair-11.gram').exists():cmd(sys.executable,'prepare_grams.py')
cmd('g++','-O3','-std=c++17','binary_more.cpp','-o','price')
cmd('g++','-O3','-std=c++17','binary_star_best.cpp','-o','star')
cmd('./price','2','2','64',out='all64.tsv');r=rows('all64.tsv')
assert len(r)==9196 and {(v[0],v[1])for v in r}=={(i,j)for i in range(209)for j in planes}
q=sum(v[-1]>0 for v in r);print('first price',q,flush=True)
cmd('./price','2','2','384','all64.tsv',out='rest384.tsv');s=rows('rest384.tsv')
assert [(v[0],v[1])for v in s]==[(v[0],v[1])for v in r if not v[-1]]
p=sum(v[-1]>0 for v in s);print('additional prices',p,flush=True)
cmd('./star','rest384.tsv','800000','2',out='links.tsv');t=rows('links.tsv')
assert [v[:7]for v in t]==[v[:7]for v in s if not v[-1]] and all(v[-2]>=0 for v in t)
assert (q,p,len(t))==(4044,2242,2910)
print('all 44 x 209 joint cases covered; max/sum visits',max(v[-1]for v in t),sum(v[-1]for v in t))
print('sha256 of sorted <chart plane d -1 a b words site visits> records',hashlib.sha256(''.join(' '.join(map(str,v))+'\n'for v in sorted(t)).encode()).hexdigest())

assert (max(v[-1]for v in t),sum(v[-1]for v in t))==(449128,100577006)
assert hashlib.sha256(''.join(' '.join(map(str,v))+'\n'for v in sorted(t)).encode()).hexdigest()=='869b698faaf5c8ffec689cd6726f5cb5284459a8ea4350c7964a8c96f508d37f'
