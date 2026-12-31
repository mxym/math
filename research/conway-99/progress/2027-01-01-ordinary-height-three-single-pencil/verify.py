from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile
from subprocess import run
import sys,json
def main():
 if not __debug__:raise RuntimeError('run without -O')
 d=Path(__file__).resolve().parent
 with TemporaryDirectory()as td:
  t=Path(td)
  for p in d.iterdir():
   if p.suffix in ('.py','.cjs'):copyfile(p,t/p.name)
  def cmd(*args):run(args,cwd=t,check=True)
  cmd('node','cat18.cjs')
  for n in ('corepack','coreref'):cmd(sys.executable,'-B',n+'.py')
  assert [len(json.loads((t/f).read_bytes()))for f in ('core18.json','coreparts.json','coreparts2.json')]==[26,1893,561]
  cmd(sys.executable,'-B','ports.py')
  print('PASS: any independent-shore true 018 with a height-three station pays at most one opposite triple.')
if __name__=='__main__':main()
