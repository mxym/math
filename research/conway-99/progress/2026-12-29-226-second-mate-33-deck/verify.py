from pathlib import Path
import subprocess as sp,sys,tempfile
from collections import Counter
from itertools import combinations
here=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
 mass=sp.check_output([sys.executable,'-IB',str(here/'seed.py')])
 ex=Path(d)/'atlas'
 sp.run(['c++','-std=c++17','-O2',str(here/'atlas.cpp'),'-o',str(ex)],check=True)
 out=sp.run([str(ex),'0','19200','0'],input=mass,stdout=sp.PIPE,stderr=sp.PIPE,check=True).stderr.decode()
 print(out,end='');assert 'stage0 4800 14400; weighted 12096000 36288000' in out
 assert 'stage1 4800 14400; weighted 12096000 36288000' in out
def match(V):
 if not V:yield ();return
 i,*rest=V
 for j in rest:
  for p in match([k for k in rest if k!=j]):yield ((i,j),)+p
tot=0;C=Counter()
for M in match(list(range(12))):
 tot+=1
 if any(i^1==j for i,j in M):continue
 B=dict((*M,*[(j,i)for i,j in M]));seen=set();cs=[]
 for i in range(12):
  if i in seen:continue
  v=i;n=0
  while v not in seen:seen.add(v);seen.add(v^1);v=B[v^1];n+=2
  cs.append(n)
 C[tuple(sorted(cs))]+=1
assert tot==10395 and set(C)=={(12,),(4,8),(6,6),(4,4,4)}
assert sum(C.values())==sum((-1)**j*__import__('math').comb(6,j)*__import__('math').prod(range(1,12-2*j,2))for j in range(7))
ranges=[]
for s in range(7,23):
 y=(104-2*s)+23-44
 assert 53+y-78==58-2*s
 if s!=22 and not ({2*s,58-2*s}&{16,24,26}):ranges.append(s)
assert ranges==[7,9,10,11,14,15,18,19,20]
print('PASS all 10395 B-matchings, disjoint-mate alternating partition counts:',sorted(C.items()),'L half-costs',ranges)
