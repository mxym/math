"""Zhang, Yongxian. From-zero rank-38 physical edge and star replays."""
from pathlib import Path
import tempfile,subprocess,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hosts import hosts
from port import port,bank
def run():
 if not __debug__:raise RuntimeError("assertions required")
 top=Path(__file__).resolve().parent
 with tempfile.TemporaryDirectory() as td:
  d=Path(td);exe=d/'gram'
  subprocess.run(['c++','-std=c++17','-O3',str(top/'gram.cpp'),'-o',str(exe)],check=True)
  for t,(hostct,pop) in zip((13,14,15,16),((1,18),(16,420),(26,692),(410,10832))):
   with (d/'rows').open('w')as f:
    def write(b):
     assert len(b)==t and [len(B)for B in b].count(2)==16-t
     print(*(sum(1<<i for i in B)for B in b),file=f)
    st=hosts(t,write)
   assert (st['hosts'],st['full'])==(hostct,pop)
   with (d/'rows').open()as f:q=subprocess.run([str(exe),str(t)],stdin=f,text=True,capture_output=True,check=True)
   assert not q.stdout and q.stderr.splitlines()[-1].startswith(f'total {pop} 0 0 calls ')
   print(t,dict(st),q.stderr.splitlines()[-1],flush=True)
 rows=port()
 for (t,y),(loss,c) in rows.items():
  assert 65*loss+21*t-57*y>=354
 mn={t:min((d for (T,y),(d,c)in rows.items()if T==t),default=None)for t in range(1,21)}
 assert list(mn.values())==[6,10,12,12,10,12,9,9,9,9,9,6,3,3,3,None,None,None,None,None]
 delta=bank()
 for (k,m),v in delta.items():
  # P an integer and no larger than binom(m,2). Max over actual (k,m) states.
  p=min((15*m-v)//2,m*(m-1)//2)
  assert 23*p<=152*m
 print("PASS: no active all-four edge; all edge and station bills, including T=0 or N=0 palettes.",flush=True)
if __name__=='__main__':run()

