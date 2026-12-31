from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile
from subprocess import run
import sys,json
def main():
 if not __debug__:raise RuntimeError('do not disable assertions')
 d=Path(__file__).resolve().parent
 with TemporaryDirectory()as td:
  t=Path(td)
  for p in d.iterdir():
   if p.suffix in ('.py','.cpp','.cjs'):copyfile(p,t/p.name)
  def cmd(*args,**kw):run(args,cwd=t,check=True,**kw)
  def py(*args):cmd(sys.executable,'-B',*args)
  def get(name):return json.loads((t/name).read_text())
  cmd('node','cat18.cjs');py('corepack.py');py('coreref.py')
  assert [len(get(f))for f in ('core18.json','coreparts.json','coreparts2.json')]==[26,1893,561]
  py('orient22.py','4');r=get('o22-4.json');assert len(r)==20
  py('tail22.py');rows=get('o22-4tail.json')
  with (t/'dense.in').open('w')as o:
   for i,T,F in rows:
    q,p,m,h,z=r[i];n=[sum((v>>j&1)<<k for k,v in enumerate(q))for j in range(4)]
    print(i,*q,*p,*n,*m,*T,*F,file=o)
  cmd('g++','-O2','-std=c++17','dense22.cpp','-o','dense')
  with (t/'dense.in').open()as f,(t/'dense22.out').open('w')as o:cmd(t/'dense',stdin=f,stdout=o)
  boards=(t/'dense22.out').read_text().splitlines()
  assert len(boards)==201, len(boards)
  py('glue22.py');assert len(get('glue22hot.json'))==26
  py('joint.py');py('final.py')
  print('PASS. Four distinct opposite-ordinary source receipts on one true 022 cannot occur; three records per physical charged pair.')
if __name__=='__main__':main()
