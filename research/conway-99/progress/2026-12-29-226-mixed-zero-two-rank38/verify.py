"""With no arguments: rebuild enumeration and exhaust every 46-site branch.
Options: --domain only; --part I N run one disjoint residue of canonical frames."""
from pathlib import Path
import os, sys, subprocess, json
os.chdir(Path(__file__).resolve().parent);sys.path.insert(0,str(Path.cwd()))
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
from core28 import stage
from core36 import *
from time import time
if __name__=='__main__':
 rr,keep=stage();can=domains(rr,keep);tot=Counter()
 for i,o in can:tot[rr[i][4]]+=rr[i][5][0]*rr[i][5][1]
 print('covered exact 46 shadow strata',dict(tot),flush=True)
 assert tot=={4:35830,5:10312}
 from hashlib import sha256
 h=sha256(''.join(f'{i} {o} {x} {y}\n' for i,o in sorted(can)for x in range(rr[i][5][0])for y in range(rr[i][5][1])).encode()).hexdigest()
 assert h=='48021c5d131f947a60872b79c077192426cc7a4cf5e3287dedc5d77eeed8e8f1'
 print('canonical stratum digest',h,flush=True)
 if '--domain' in sys.argv:quit()
 wi,wn=(map(int,sys.argv[2:4]) if len(sys.argv)>1 and sys.argv[1]=='--part' else (0,1))
 assert 0<=wi<wn
 subprocess.run(['g++','-O3','-std=c++17','-fPIC','-shared','tree.cpp','-o',f'build-{wi}.so'],check=True)
 os.replace(f'build-{wi}.so','libjoint.so')
 from ports46 import prepare,one
 hist=Counter();nodes=Counter();opens=[];last=-1;ts=time()
 for kk,(i,o) in enumerate(can):
  if kk%wn!=wi:continue
  t,pm,n,d,k,nn=rr[i];nr=board(t,pm)
  if last!=i:dd=data(nr,n,d);last=i
  em=prepare(nr,n,d,k,o,dd);assert em is not None
  for ij in product(*[range(len(s)) for s in dd[0]]):
   tag,nv,sol=one(dd[0],em,ij,0,1);hist[k,tag]+=1;nodes[k]+=sum(nv)
   if tag:opens.append([i,o,ij,tag,sol])
  if kk%50<wn:print('part',wi,wn,'case',kk,dict(hist),'secs',round(time()-ts,1),flush=True)
 print('FINISH',dict(hist),'nodes',dict(nodes),'remaining',len(opens),flush=True)
 if opens:
  Path(f'unresolved-{wi}.json').write_text(json.dumps(opens,separators=(',',':')))
  sys.exit(1)
