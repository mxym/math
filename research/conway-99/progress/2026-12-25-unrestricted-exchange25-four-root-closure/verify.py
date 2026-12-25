from pathlib import Path
from itertools import combinations, permutations
from tempfile import TemporaryDirectory
import os,subprocess
from frames import paired
P=Path(__file__).resolve().parent
def canon(edges):
 return min(tuple(sorted(tuple(sorted((p[a],p[b])))for a,b in edges))for p in permutations(range(4)))
def types():
 es=list(combinations(range(4),2));tr=[set(combinations(a,2))for a in combinations(range(4),3)]
 have=set()
 for mask in range(64):
  E=set(es[i]for i in range(6)if mask>>i&1)
  if any(not(E&t)for t in tr)or any(sum(e in t and t<=E for t in tr)>1 for e in E):continue
  have.add(canon(E))
 target=[[(0,1),(2,3)],[(0,1),(0,2),(1,3)],[(0,1),(0,2),(1,3),(2,3)],[(0,1),(0,2),(1,2)],[(0,1),(0,2),(0,3),(2,3)]]
 assert have==set(map(canon,target)) and len(have)==5
if __name__=='__main__':
 types();B=paired();assert len(B)==589
 inp='589\n'+''.join(' '.join(map(str,[i,*b,sum(1<<x for x in r)]))+'\n'for i,(b,r) in enumerate(B))
 with TemporaryDirectory()as d:
  for source,data in [('tri.cpp',inp),('frames20.cpp',None)]:
   q=Path(d)/'check'
   subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(P/source),'-o',str(q)],check=True)
   subprocess.run([str(q)],input=data,text=True,check=True)
 print('PASS all five green graph types; no unrestricted four-pair exchange-25 support')
