"""Run cold in a temporary working directory (no NumPy/solver)."""
import subprocess,sys,tempfile,pathlib,shutil
from pathlib import Path
src=Path(__file__).resolve().parent
def call(a,**kw):return subprocess.run(a,cwd=dst,check=True,**kw)
with tempfile.TemporaryDirectory() as tmp:
 dst=Path(tmp)
 for n in ('cat18.cjs','code21.inc','half21.inc','save21.cpp','joint.cpp','verify21.py','exact21-0.json','exact21-2.json'):shutil.copy(src/n,dst/n)
 call(['node','cat18.cjs']);call([sys.executable,'-IB','verify21.py'])
 for c in ['save21','joint']:call(['c++','-std=c++17','-O3',c+'.cpp','-o',c])
 ls=(dst/'embdata').read_text().splitlines();targets=[i for i in ls[26:] if tuple(map(int,i.split()[:2])) in {(0,21),(0,28),(0,29)}]
 assert len(targets)==3
 call(['./save21'],input=('\n'.join(ls[:26]+targets)+'\n').encode())
 out=[]
 for i in (21,28,29):
  r=call(['./joint','0',str(i)],capture_output=True,text=True);out.append(tuple(map(int,r.stdout.split())))
 assert out==[(0,21,4248048,0),(0,28,764664,0),(0,29,639932,0)]
 print('PASS: double marks',out,'56 singleton reductions are not a singleton exclusion.')
