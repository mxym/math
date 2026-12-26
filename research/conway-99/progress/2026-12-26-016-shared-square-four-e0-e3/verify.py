#!/usr/bin/env python3
"""Angle four: 28-point parents at a shared actual graph square, all isomorphism orbits, exact extension."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,os,re,sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shapes import ixsh,autom
p=argparse.ArgumentParser()
p.add_argument('--matching',type=int,choices=[0,1,2,3],required=True)
p.add_argument('--jobs',type=int,default=2);p.add_argument('--shapes',type=int,nargs='*',choices=range(1,19))
p.add_argument('--shards',type=int,default=4);p.add_argument('--enum-only',action='store_true')
p.add_argument('--limit',type=int,default=0,help='positive caps cause inconclusive on first unfinished board; 0 unbounded')
p.add_argument('--dir',type=Path,default=None,help='persist intermediate full charts and stdout')
a=p.parse_args()
D=Path(__file__).resolve().parent;keys=list(ixsh());assert len(keys)==len(set(keys))==18
assert 1<=a.jobs<=128 and 1<=a.shards<=64 and a.limit>=0
indices=a.shapes or list(range(1,19));assert len(indices)==len(set(indices))
def main(dr):
 dr.mkdir(parents=True,exist_ok=True);prog=dr/'verify6'
 subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(D/'check.cpp'),'-o',str(prog)],check=True)
 for n in indices:
  (dr/f'group-{n}').write_text(''.join(' '.join(map(str,h))+'\n'for h in autom(keys[n-1])))
 def run(t):
  n,k=t;ns=1 if a.enum_only else a.shards;key=keys[n-1]
  cmd=[str(prog),*map(str,key),str(dr/f'group-{n}'),str(k),str(ns),str(dr/f'unresolved-{n}-{k}'),str(a.matching)]
  env={**os.environ,'ELIM':str(a.limit)};env.pop('ENUM_ONLY',None)
  if a.enum_only:env['ENUM_ONLY']='1'
  r=subprocess.run(cmd,capture_output=True,text=True,env=env);(dr/f'log-{n}-{k}').write_text(r.stdout+r.stderr)
  if r.returncode:raise RuntimeError((n,k,r.returncode,r.stdout,r.stderr))
  m=re.search(r'nodes (\d+) solutions (\d+) orbits (\d+) survivor (\d+) reasons ([0-9 ]+) visits (\d+) maxorder (\d+)',r.stdout)
  assert m and int(m[4])==0,(n,k,r.stdout); raws,orb,nsrch,md=map(int,(m[2],m[3],m[6],m[7]));cnt=list(map(int,m[5].split()))
  assert len(cnt)==6 and cnt[0]==0
  if not a.enum_only:assert sum(cnt)==len(range(k,orb,ns))
  print('ENUM'if a.enum_only else 'CLOSED',n,k,ns,'named',raws,'orbits',orb,'extension nodes',nsrch,'depth',md,flush=True);return n,k,raws,orb,nsrch,md
 with ThreadPoolExecutor(a.jobs) as e:res=list(e.map(run,((n,k)for n in indices for k in range(1 if a.enum_only else a.shards))))
 for n in indices:
  z=[v for v in res if v[0]==n];assert len(set(v[2:4]for v in z))==1
  print('TOTAL',n,z[0][2],z[0][3],sum(v[4]for v in z),max(v[5]for v in z),flush=True)
 if not a.enum_only and set(indices)==set(range(1,19)):print('PASS all 18 gluings of a shared square at the selected 024 matching number.')
 else:print('SCOPED RUN: enumeration only or incomplete shape set; not a full theorem.')
if a.dir:main(a.dir.resolve())
else:
 with TemporaryDirectory()as td:main(Path(td))
