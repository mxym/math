import hashlib,json,os,subprocess,sys,shutil
from pathlib import Path
P=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prepare(W):
 W.mkdir(parents=True,exist_ok=True)
 for k,h in [('marked40.cpp','005e4bac9bec9439800fcefc8199c86298bbd28f475468f8af3ef221e4355659'),('marked47.cpp','7407aa38b4d9f4332c72478d0a73714b8ca7cc0d2e80b3c0f463812c462c91ed'),('run47.py','5e78b97e780fc360d5b7277d17cef377dc60f515920ebfd7998687db472fb647')]:
  assert sha(P/k)==h;shutil.copyfile(P/k,W/k)
  if k.endswith('.cpp'):
   subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(W/k),'-o',str(W/k[:-4])],check=True)
 def run(lo=None):
  p=W/('catalog40.tsv' if lo is None else f'rank-{lo}.ok')
  with p.with_suffix('.tmp').open('wb') as o:subprocess.run([W/'marked40']+([]if lo is None else[str(lo),str(min(lo+10000,81142))]),stdout=o,cwd=W,check=True)
  p.with_suffix('.tmp').replace(p)
 run();assert sha(W/'catalog40.tsv')=='4cfda3522b918f8c6222ab2e0c0b4001a7a2bd93551d98f7e475f75097a46600'
 from collections import Counter
 S=Counter()
 for lo in range(0,81142,10000):
  run(lo)
  for line in (W/f'rank-{lo}.ok').read_text().splitlines():
   i,g,m,r,d=map(int,line.split());S[r,d]+=1
 assert S=={(36,-1):4434,(36,1):8769,(37,-1):34065,(37,1):33874};print('PASS 81142 rooted initial masks and discriminants',flush=True)
if __name__=='__main__':
 W=Path(sys.argv[1]).resolve()
 if len(sys.argv)==2:prepare(W)
 else:
  assert len(sys.argv)==5 and sha(W/'marked47.cpp')=='7407aa38b4d9f4332c72478d0a73714b8ca7cc0d2e80b3c0f463812c462c91ed'
  subprocess.run([sys.executable,'-IBu',str(W/'run47.py'),*sys.argv[2:]],cwd=W,check=True)

