from itertools import combinations
"""Run beside the verified 1318a0b four-low-chart release's Python, C++ and
pure inputs; this reconstructs the 4 isolated and 9 nonisolated low-chart types."""
from parse_cov import raw_table
from subprocess import run
from tempfile import TemporaryDirectory
from pathlib import Path
import json
if __name__=='__main__':
 with TemporaryDirectory()as d:
  exe=str(Path(d)/'rootcheck')
  run(['c++','-O2','-std=c++17','replay_cov.cpp','-o',exe],check=True)
  old=run([exe],input=''.join(' '.join(map(str,a))+'\n'for a in raw_table()),text=True,capture_output=True,check=True)
  rows=[tuple(map(int,v.split()))for v in old.stdout.splitlines()];assert len(rows)==11153
  data=[json.loads(v)for v in Path('root_farkas_15.jsonl').read_text().splitlines()]
  imp=run([exe,'infeasible'],input=''.join(' '.join(map(str,[c,1,*[-z for z in mu],*[0]*105]))+'\n'for c,den,mu,gap,sz in data),text=True,capture_output=True,check=True)
  D=dict(tuple(map(int,v.split()))for v in imp.stdout.splitlines());assert len(D)==222 and min(D.values())>0
  data={}
  for c,h,e,m,iso,t in rows:
   if c in D or h<=0 or not t or h>=15:continue
   g=[set()for _ in range(7)];out=[0]*7
   for i,j in combinations(range(7),2):
    typ=c>>(j*(j-1)+2*i)&3
    if typ:out[i if typ==1 else j]+=1
    else:g[i].add(j);g[j].add(i)
   ts=[s for s in combinations(range(7),3)if all(j in g[i]for i,j in combinations(s,2))]
   if any(len(set(a)&set(b))<=1 for a,b in combinations(ts,2)):continue
   P=[i for i in range(7)if len(g[i])+out[i]==6]
   assert len(P)==3 and all(j in g[i]for i,j in combinations(P,2))
   deg=tuple(sorted(len(g[i])for i in P));assert deg==((2,2,2)if iso else(2,2,3))
   data.setdefault(deg,[]).append((h,c))
  assert len(data[2,2,2])==4 and len(data[2,2,3])==9
  for deg,ar in sorted(data.items()):print(deg,sorted(ar))
