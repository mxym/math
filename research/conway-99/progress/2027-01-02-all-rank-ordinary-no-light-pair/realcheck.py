"""Rank-free check on exact physical graphs and integer negative directions only."""
from pathlib import Path
import os,sys,ctypes.util,subprocess,argparse,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from front import sha,rows,run
here=Path(__file__).resolve().parent
def main(t,cap,phase,part,ledger):
 sys.path.insert(0,str(cap));from core import A,D
 os.chdir(t)
 if phase in ('all','prepare'):
  assert sha('positive.raw')=='1230f88d8102756a49d2eea6ac71594255c16f37160da57243ad05275d6beaec'
  cc=os.environ.get('CXX','g++');libs=[]
  for l in ('lapack','blas'):
   z=ctypes.util.find_library(l);assert z;libs.append('-l:'+z if z.startswith('lib')and'.so'in z else '-l'+l)
  subprocess.run([cc,'-O3','-std=c++17',str(here/'realonly.cpp'),'-o','realonly',*libs],check=True)
  roles=[sum(not(A[i]&sum(1<<j for j in spec)) for i in priv)for spec,ff,priv in D.values()]
  assert roles==[1,0,1,2,2,2]
  with open('positive.raw','rb')as f,open('real.one','wb')as out:
   for l in f:
    h=int(l.split()[1])
    if (roles[h//24]==1)!=(roles[h//4%6]==1):out.write(l)
  assert rows('real.one')==7009
  run(t/'search','real.one','real.one.keep','real.one.log',(999999,1,300))
  assert rows('real.one.keep')==42
  run(t/'search','real.one.keep','real.one.end','real.one.endlog',(999999,1,7500))
  assert Path('real.one.end').stat().st_size==0 and Path('real.one.endlog').read_text().splitlines()[-1]=='TOTAL 42 good 0'
  print('Rank-free single-private cases: 7009 -> 42 -> 0.',flush=True)
 if phase in ('all','part','summary'):
  data=json.loads(ledger.read_text())
 if phase in ('all','part'):
  for k in range(32)if phase=='all'else [part]:
   sk='%02d'%k;d=data[sk];inn='in.'+sk;col='rcols.'+sk;assert sha(inn)==d['in']and rows(inn)==d['n']
   run(t/'search',inn,col,'rcols.'+sk+'.log',(999999,1,75,'emit'))
   assert rows(col)==2*d['keep'] and Path('rcols.'+sk+'.log').read_text().splitlines()[-1]=='TOTAL %d good %d'%(d['n'],d['keep'])
   kf='real.rem.'+sk;run(t/'realonly',col,kf,'real.fast.'+sk,(180,9))
   lines=Path(kf).read_bytes().splitlines(keepends=True);assert len(lines)==len(set(lines))==d['deep']
   assert Path('real.fast.'+sk).read_text().splitlines()[-1]=='TOTAL %d %d'%(d['keep'],d['deep'])
   m=set(lines);deep='dcols.'+sk
   with open(col,'rb')as f, open(deep,'wb')as out:
    for l in f:
     z=next(f);assert z.startswith(b'COL ')
     if l in m:out.write(l+z)
   assert rows(deep)==2*len(m) and sha(kf)==d['tail_sha']
   import hashlib
   ch=hashlib.sha256()
   with open(col,'rb')as f:
    for l in f:ch.update(l);assert next(f).startswith(b'COL ')
   assert ch.hexdigest()==d['keep_sha']
   run(t/'realonly',deep,'real.end.'+sk,'real.deep.'+sk,(5000,14))
   assert Path('real.end.'+sk).stat().st_size==0 and Path('real.deep.'+sk).read_text().splitlines()[-1]=='TOTAL %d 0'%len(m)
   print('Rank-free',sk,d['n'],d['keep'],d['deep'],0,flush=True)
 if phase in ('all','summary'):
  assert len(data)==32 and sum(d['n']for d in data.values())==100410
  for sk,d in data.items():
   assert sha('in.'+sk)==d['in']
   assert Path('real.fast.'+sk).read_text().splitlines()[-1]=='TOTAL %d %d'%(d['keep'],d['deep'])
   assert Path('real.end.'+sk).stat().st_size==0 and Path('real.deep.'+sk).read_text().splitlines()[-1]=='TOTAL %d 0'%d['deep']
  assert Path('real.one.end').stat().st_size==0 and Path('real.one.endlog').read_text().splitlines()[-1]=='TOTAL 42 good 0'
  print('PASS 107419 individual boards including all 7009 single-private, no modular rank test.')
