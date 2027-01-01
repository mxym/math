from pathlib import Path
import os,sys,shutil,tempfile,subprocess,hashlib,argparse
D=Path(__file__).resolve().parent
if __name__=='__main__':
 if not __debug__:raise ValueError('assertions required')
 p=argparse.ArgumentParser();p.add_argument('--workdir',type=Path);p.add_argument('--pysat-path',type=Path);p.add_argument('--front',action='store_true');p.add_argument('--reuse-front',action='store_true');p.add_argument('--range',type=int,nargs=2,default=[0,116]);s=p.parse_args()
 w=tempfile.TemporaryDirectory()if not s.workdir else None;t=Path(w.name if w else s.workdir).resolve();t.mkdir(exist_ok=True,parents=True);assert t!=D
 env=os.environ.copy()
 if s.pysat_path:env['PYTHONPATH']=str(s.pysat_path.resolve())+os.pathsep+env.get('PYTHONPATH','')
 def run(*a):subprocess.run(a,cwd=t,env=env,check=True)
 for f in D.iterdir():
  if f.suffix in ('.py','.cjs','.cpp','.tsv'):shutil.copyfile(f,t/f.name)
 run(sys.executable,'-B','corecheck.py')
 if not s.reuse_front:
  run('node','cat18.cjs')
  for f in ['corepack.py','coreref.py','rootorbits.py']:run(sys.executable,'-B',f)
 for l in (D/'front.sha256').read_text().splitlines():
  h,n=l.split();assert hashlib.sha256((t/n).read_bytes()).hexdigest()==h,n
 if not s.front:
  run('c++','-std=c++17','-O2','rupcheck.cpp','-o','rupcheck')
  run(sys.executable,'-B','all46.py',*map(str,s.range))
