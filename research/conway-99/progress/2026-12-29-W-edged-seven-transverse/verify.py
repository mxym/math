"""Regenerate the physical word inventories and both complete same-shore edge searches."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from collections import Counter
from time import monotonic
import runpy
src=Path(__file__).resolve().parent
words=runpy.run_path(str(src/"seven.py"))["run"]()
assert len(words)==726
G=[[22,-6,-6,-6,-6,-6,-6],[-6,22,6,6,6,-6,-6],[-6,6,22,6,-6,6,-6],[-6,6,6,22,-6,-6,6],[-6,6,-6,-6,22,6,6],[-6,-6,6,-6,6,22,6],[-6,-6,-6,6,6,6,22]]
for deck in words:
 def sg(t,i):return 1-2*(t>>6) if i==0 else 2*((t>>(6-i))&1)-1
 assert all(sum(sg(t,i)for t in deck)==0 for i in range(7))
 assert all(sum(sg(t,i)*sg(t,j)for t in deck)==G[i][j]for i in range(7)for j in range(7))
inp=''.join(' '.join(map(str,w))+'\n'for w in words)
with TemporaryDirectory()as d:
 exe=Path(d)/'edges';run(['c++','-std=c++17','-O3',src/'edges.cpp','-o',exe],check=True)
 for e in (1,2):
  p=run([exe,str(e)],input=inp,capture_output=True,text=True,check=True);l=[tuple(map(int,z.split()))for z in p.stdout.splitlines()]
  assert len(l)==726 and all(a==i and n==0 and graphs==0 for i,(a,n,n1,n2,graphs)in enumerate(l))
  print('e',e,'inventories',len(l),'degree/clean-star screens',sum(x[2]for x in l),sum(x[3]for x in l),'real-cap mothers',sum(x[4]for x in l),flush=True)
print('PASS: every edged pure-seven W root has a distinct edged transverse 022.')
