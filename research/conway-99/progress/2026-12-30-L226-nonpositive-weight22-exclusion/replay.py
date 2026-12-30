"""No optimizer or graph software. Generator/strict arithmetic checks/full physical graph search in a fresh directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,os,sys
S=Path(__file__).resolve().parent;run=subprocess.run
def main():
 with TemporaryDirectory()as tmp:
  t=Path(tmp)
  def call(cmd,src=None,out=None,err=None):
   import contextlib
   with contextlib.ExitStack()as e:
    a=e.enter_context((t/src).open('rb'))if src else None
    b=e.enter_context((t/out).open('wb'))if out else None
    c=e.enter_context((t/err).open('wb'))if err else None
    run(cmd,cwd=t,stdin=a,stdout=b,stderr=c,check=True)
  call([sys.executable,'-B',str(S/'verify.py')])
  call([sys.executable,'-IB',str(S/'parents.py')],out='shapes')
  call([sys.executable,'-IB',str(S/'symmetry.py')],out='autos')
  call([sys.executable,'-B',str(S/'branches.py'),'FF'],out='ff.txt')
  call([sys.executable,'-B',str(S/'branches.py'),'T'],out='Tpop')
  for name in ['frames','near','outside']:
   call([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(S/(name+'.cpp')),'-o',str(t/name)])
  call(['./frames'],src='shapes',out='pairs',err='pairs.count')
  ns=sum(1 for l in (t/'pairs').open());assert ns==54700;print('both opposite-direction mothers: 59 skeletons,',ns,'physical root boards',flush=True)
  call(['./near'],src='pairs',out='sites',err='sites.count')
  nc=sum(l.startswith(b'C ')for l in(t/'sites').open('rb'));assert nc==10851
  print((t/'sites').read_text().split('screens ')[1].split('hist ')[0],end='',flush=True)
  call(['./outside'],src='sites',out='survivors',err='rept')
  rs=(t/'rept').read_text().splitlines();print(rs[-2],flush=True);z=rs[-1];a=z.split()
  assert a[0]=='END' and int(a[1])==nc and int(a[3])+int(a[2])>=nc
  print(z,'independent profiles still feasible:',int(a[4]),flush=True)
  assert int(a[4])==0 and (t/'survivors').stat().st_size==0
if __name__=='__main__':main()
