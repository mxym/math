"""Conditional supplement replay. Does not assert a complete atlas unless the verified complete prior sparse file is supplied."""
from pathlib import Path
import sys,runpy,tempfile,subprocess,shutil,hashlib,json,os,argparse
H=Path(__file__).resolve().parent
def run(p,*a,**kw):return subprocess.run([str(p),*map(str,a)],check=True,**kw)
def build(t,m5,base,grid):
 cxx=os.environ.get('CXX','g++');runpy.run_path(str(m5/'verify.py'))['build'](t,base,grid,cxx)
 text=(m5/'evaluate_weak.cpp').read_text();pre,mark,_=text.partition('struct Weak {');assert mark
 shutil.copyfile(H/'joint.hpp',t/'joint.hpp');shutil.copyfile(H/'direct.hpp',t/'direct.hpp')
 (t/'cert.cpp').write_text(pre.replace('#include "solo.hpp"','#include "joint.hpp"')+(H/'signmain.inc').read_text())
 (t/'direct.cpp').write_text(pre+(H/'directmain.inc').read_text())
 for k in ('cert','direct'):run(cxx,'-O3','-std=c++17','-I',base,t/(k+'.cpp'),'-o',t/k)
def check(lines,store,m5,base,grid):
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);build(t,m5,base,grid)
  W=[list(map(int,l.split()))for l in lines];assert len({tuple(r[:6]) for r in W})==len(W) and all(len(r)==9 and r[6]>0 for r in W)
  raw=''.join(' '.join(map(str,w[:6]))+'\n'for w in W)
  res=run(t/'direct',input=raw,text=True,stdout=subprocess.PIPE).stdout.splitlines()
  assert len(res)==len(W);rows=[list(map(int,z.split()))for z in res]
  assert all(r[:6]==v[:6]and len(v)==8 and v[7]>=0 for r,v in zip(W,rows))
  rem=[w for w in rows if not w[7]];print('H direct prices',len(rows),len(rows)-len(rem),'min',min((w[7]for w in rows if w[7]),default=None),flush=True)
  sel=''.join(' '.join(map(str,w[:6]))+'\n'for w in rem)
  output=run(t/'cert',input=sel,text=True,stdout=subprocess.PIPE).stdout.splitlines()
  hs=[tuple(map(int,v.split()[1:7]))for v in output if v.startswith('H ')]
  assert hs==[tuple(v[:6])for v in rem]
  hits=[];counts=[];tags=[];current=None
  for l in output:
   a=l.split()
   if a[0]=='H':
    if current is not None:assert len(tags)==current and len(set(tags))==current
    current=int(a[-1]);assert current>=0;counts.append(current);tags=[];row=a[1:7]
   elif a[0]=='F':tags.append(tuple(a[1:3]));hits.append('-'.join([*row,*a[1:3]]))
   else:raise ValueError('unrecognised verifier line')
  if current is not None:assert len(tags)==current and len(set(tags))==current
  assert set(store)==set(hits) and len(hits)==len(set(hits)),('uncovered or extra sign prices',len(hits),len(store),set(hits)-set(store))
  got,n,cols,gap=runpy.run_path(str(H/'sign_verify.py'))['check'](output,store,runpy.run_path(str(base/'material.py'))['make'])
  assert len(got)==n==len(hits)
  print('Joint complete',len(rem),'with one or more possibilities',sum(c>0 for c in counts),'physical sign prices',n,'columns',cols,'min gap',gap,flush=True)
  return len(rows),len(rem),len(hits),cols,gap
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--m5',type=Path,default=H.parent/'2026-12-28-rank38-fourth-entry-exclusion');p.add_argument('--base',type=Path,default=H.parent/'2026-12-28-double121-real-rank-at-least-36');p.add_argument('--grid',type=Path,default=H.parent/'2026-12-28-rank38-double121-six-grids');p.add_argument('--sparse',type=Path);p.add_argument('--prices',type=Path,default=H/'prices.json')
 a=p.parse_args();m5=a.m5.resolve();base=a.base.resolve();g=a.grid.resolve();f=a.sparse or (m5/'possible.tsv');data=f.read_bytes();pr=json.loads(a.prices.read_text())
 if a.sparse:print('PARTIAL input file explicitly selected')
 else:
  m=json.loads((m5/'manifest.json').read_bytes());assert hashlib.sha256(data).hexdigest()==m['sparse'] and m['n']==1022407
  print('Published complete prior sparse inventory; its full underlying atlas must be verified as specified in the paper.')
 out=check(data.decode().splitlines(),pr,m5,base,g)
 print('PASS', 'PARTIAL' if a.sparse else 'complete conditional on independently checked prior atlas',out)
