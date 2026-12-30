"""Generate the entire marked domain. Do not treat an incomplete run as a conclusion."""
from pathlib import Path
import concurrent.futures as cf, subprocess, tempfile, os, sys
src=Path(__file__).resolve().parent
def run(jobs=2,pattern=range(59)):
 with tempfile.TemporaryDirectory() as tmp:
  tmp=Path(tmp); shapes=tmp/'shapes'
  with shapes.open('w') as out:
   subprocess.run([sys.executable,'-IB',str(src/'parents.py')],cwd=tmp,stdout=out,check=True)
  with (tmp/'autos').open('w') as out:
   subprocess.run([sys.executable,'-IB',str(src/'symmetry.py')],cwd=tmp,stdout=out,check=True)
  assert len(shapes.read_text().splitlines())==59
  v=tmp/'verify';subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17',str(src/'verify.cpp'),'-o',str(v)],check=True)
  def one(i):
   with shapes.open() as f:
    q=subprocess.run([str(v),str(i)],cwd=tmp,stdin=f,stdout=subprocess.PIPE,text=True)
   if q.returncode:raise RuntimeError((i,q.returncode,q.stdout))
   a=list(map(int,q.stdout.split()));assert len(a)==26 and a[0]==i and a[8]==a[23]==0
   return a
  with cf.ThreadPoolExecutor(max_workers=jobs)as pool:
   fut=[pool.submit(one,i)for i in pattern];result=[]
   for p in cf.as_completed(fut):
    a=p.result();result.append(a);print('shape',*a,flush=True)
  total=list(map(sum,zip(*result)));print('TOTAL',len(result),*total[1:],flush=True)
if __name__=='__main__':run(int(sys.argv[1])if len(sys.argv)>1 else 2,list(map(int,sys.argv[2:]))if len(sys.argv)>2 else range(59))
