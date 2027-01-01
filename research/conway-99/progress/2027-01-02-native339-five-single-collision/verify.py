"""Rebuild 313 physical 18-site parent domains, then check two complete inter-frame role products."""
from pathlib import Path
from hashlib import sha256
import os,sys,tempfile,subprocess,collections
h=Path(__file__).resolve().parent
up=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else h.parent/'2027-01-02-native339-five-matched-fork'
env={**os.environ,'OPENBLAS_NUM_THREADS':'1'}
with tempfile.TemporaryDirectory() as d:
 d=Path(d);bin=d/'join'
 subprocess.run(['c++','-O2','-std=c++17',str(h/'join.cpp'),'-o',str(bin)],check=True)
 data=subprocess.check_output([sys.executable,'-IB',str(h/'roles.py'),str(up)],env=env)
 cnt=collections.Counter();idx=set()
 for line in data.splitlines():
  a=list(map(int,line.split()));i,n=a[:2]; assert i not in idx;idx.add(i)
  k=n+20;cl,fo=a[k:k+2];assert 0<=cl<=fo<=1
  sz=a[k+20];assert len(a)==k+21+3*sz
  cnt[n,fo,cl]+=1
 assert cnt=={(0,1,1):5,(1,0,0):10,(1,1,0):46,(1,1,1):8,(2,0,0):88,(2,1,0):77,(3,0,0):47,(3,1,0):19,(4,0,0):13}
 for mode,expect,rows in [(0,[1280,6600,3960,1040],10),(1,[8192],64)]:
  out=subprocess.check_output([str(bin),str(mode)],input=data).decode().splitlines()
  assert out[0]=='self 1288'
  seen=[list(map(int,s.split()[1:]))for s in out if s.startswith('row ')]
  totals=[list(map(int,s.split()[1:]))for s in out if s.startswith('total ')]
  assert len(seen)==rows and all(k[-1]==0 for k in seen)
  assert totals==[[1,i+1,t,0]for i,t in enumerate(expect)]
  print('alignment mode',mode,'first rows',rows,'coverage',totals,'open 0')
 print('complete 313 labels',sorted(cnt.items()),'source',sha256(data).hexdigest())

