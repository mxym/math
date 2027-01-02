"""Zhang, Yongxian. Exhaust the physical stage; an unresolved record fails visibly."""
from pathlib import Path
from hashlib import sha256
import argparse,sys,subprocess,tempfile
sys.path.insert(0,str(Path(__file__).resolve().parent))
from transports import rows as checked_map
D=Path(__file__).resolve().parent
PIN='ae8f94217a21c66ae1bd5834f37b9e4b511a5f0517a0cf2273651d5a8c3e5d2b'
def main():
 if not __debug__:raise RuntimeError('assertions required')
 p=argparse.ArgumentParser();p.add_argument('--input',type=Path);p.add_argument('--root',type=Path,default=D.parent);p.add_argument('--lo',type=int,default=0);p.add_argument('--hi',type=int,default=19923);p.add_argument('--chunk',type=int,default=64);a=p.parse_args()
 assert 0<=a.lo<=a.hi<=19923 and a.chunk>0
 with tempfile.TemporaryDirectory()as td:
  w=Path(td)
  if a.input is None:
   f=w/'whole.data';src=a.root/'2027-01-02-ordinary-eleven-edge-excludes-twenty-two'/'verify.py';subprocess.run([sys.executable,'-IBu',str(src),'--root',str(a.root),'--export',str(f)],check=True)
  else:f=a.input
  b=f.read_bytes();assert sha256(b).hexdigest()==PIN;r=b.splitlines(keepends=True);assert len(r)==34853
  c=w/'canon';subprocess.run(['c++','-std=c++17','-O3',str(D/'canon.cpp'),'-o',str(c)],check=True)
  cert=subprocess.run([str(c)],input=b,capture_output=True,check=True).stdout
  mp=checked_map(b,cert);r=[r[k]for k in sorted(set(mp))];assert len(r)==19923
  ex=w/'end';subprocess.run(['c++','-std=c++17','-O3',str(D/'extend.cpp'),'-o',str(ex)],check=True)
  n5=n6=0
  for lo in range(a.lo,a.hi,a.chunk):
   hi=min(a.hi,lo+a.chunk);v=subprocess.run([str(ex)],input=b''.join(r[lo:hi]),capture_output=True,check=True)
   rows=v.stdout.splitlines();assert len(rows)==hi-lo
   for j,row in enumerate(rows):
    who,live,n,node,rank=map(int,row.split());assert (who,live)==(j,0),(lo+j,tuple(map(int,row.split())))
    assert rank in(5,6)and n>=0 and node>0;n5+=rank==5;n6+=rank==6
   print('checked',lo,hi,'rank 5/6',n5,n6,flush=True)
  print('PASS',a.lo,a.hi,n5,n6)
if __name__=='__main__':main()
