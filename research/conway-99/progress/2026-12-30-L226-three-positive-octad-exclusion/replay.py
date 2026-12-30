"""Full physical octad exclusion for t=3. The optional integer argument is worker count (default 1)."""
from pathlib import Path
import sys,subprocess,os,contextlib,hashlib,concurrent.futures,tempfile
import prune
S=Path(__file__).resolve().parent
def main():
 jobs=int(sys.argv[1])if len(sys.argv)>1 else 1
 assert 1<=jobs<=32
 with tempfile.TemporaryDirectory()as tmp:
  t=Path(tmp); live=prune.prune()
  def call(cmd,src=None,out=None,err=None,env=None):
   with contextlib.ExitStack()as stack:
    a=stack.enter_context((t/src).open('rb')) if src else None
    b=stack.enter_context((t/out).open('wb')) if out else None
    c=stack.enter_context((t/err).open('wb')) if err else None
    subprocess.run(cmd,cwd=t,stdin=a,stdout=b,stderr=c,env=env,check=True)
  (t/'indices').write_text(' '.join(map(str,live[3])))
  call([sys.executable,'-B',str(S/'orient.py')],'indices','oriented')
  assert len((t/'oriented').read_text().splitlines())==300
  call([sys.executable,'-IB',str(S/'parents.py')],out='shapes')
  call([sys.executable,'-IB',str(S/'symmetry.py')],out='autos')
  assert len((t/'shapes').read_text().splitlines())==59
  for x in ['frames','outside']:
   call([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(S/(x+'.cpp')),'-o',str(t/x)])
  call(['./frames'],'shapes','boards','parents.log')
  boards=(t/'boards').read_bytes();assert len(boards.splitlines())==54700
  print('regenerated 59 parents / 54700 marked boards / 300 oriented profiles',hashlib.sha256(boards).hexdigest(),flush=True)
  def one(r):
   env={k:v for k,v in os.environ.items()if k not in ('N8','ROWMOD','ROWRES','D8','O8F')};env.update(O8F='oriented',ROWMOD='32',ROWRES=str(r))
   call(['./outside'],'boards',str(r)+'.out',str(r)+'.err',env)
   rows=(t/(str(r)+'.out')).read_text().splitlines();a,ns,d=map(str.split,rows)
   assert a[0]=='END' and int(a[1])==54700 and all(int(v)==0 for v in a[5:14]) and a[14]=='cover' and a[16:18]==['live','0'] and a[18]=='options'
   assert d[0]=='DFS' and d[2]=='leaf' and d[4]=='pass' and d[6:]==['TIME','0']
   print('partition',r,'leaves',d[3],'outside',a[15],'live 0 timeout 0',flush=True)
   return tuple(map(int,[*a[2:5],ns[1],ns[2],d[1],d[3],d[5],a[15],a[19]]))
  with concurrent.futures.ThreadPoolExecutor(max_workers=jobs)as ex:counts=list(ex.map(one,range(32)))
  print('TOTAL',*[sum(v) for v in zip(*counts)],'live 0 timeout 0')
if __name__=='__main__':main()
