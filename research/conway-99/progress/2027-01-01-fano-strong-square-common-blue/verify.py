"""Unbounded row replay. An explicit half-open range replays that slice only."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from subprocess import run
import sys,os
if not __debug__:raise RuntimeError("enable assertions")
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from chart import chart
rows=chart()
assert sha256(''.join(rows).encode()).hexdigest()=='096f70ec42c2b2597c926fca6cdca3bdda4922e91e43bd7e72e8d9b791a43fb7'
assert len(sys.argv) in (1,3)
lo,hi=(0,len(rows))if len(sys.argv)==1 else map(int,sys.argv[1:])
assert 0<=lo<hi<=len(rows)
with TemporaryDirectory() as tmp:
 exe=Path(tmp)/'check'
 run([os.environ.get('CXX','g++'),'-std=c++17','-O3',P/'check.cpp','-o',exe],check=True)
 total=peak=0
 for i in range(lo,hi,8):
  j=min(hi,i+8)
  a=run([exe],input=''.join(rows[i:j]),text=True,capture_output=True,check=True)
  seq=[s.split() for s in a.stderr.splitlines()]
  assert [int(x) for x,n,status in seq]==list(range(i,j))
  assert all(status=='CLOSED' and int(n)>=0 for x,n,status in seq)
  cnt=[int(n) for x,n,status in seq]
  assert a.stdout.split()==['PASS',str(j-i),str(sum(cnt)),str(max(cnt))]
  total+=sum(cnt);peak=max(peak,max(cnt))
  print('checked',i,j,sum(cnt),max(cnt),flush=True)
 print('PASS range',lo,hi,'total',total,'peak',peak)

