from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,os,re
d=Path(__file__).resolve().parent
shapes=subprocess.check_output([sys.executable,'-IB',str(d/'shapes.py')],text=True).strip().splitlines()
assert len(shapes)==18 and len(set(shapes))==18
with TemporaryDirectory() as td:
 p=Path(td)/'v'
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(d/'verify.cpp'),'-o',str(p)],check=True)
 for e,expected in ((1,1172),(2,0)):
  total=cnt=0
  for i,s in enumerate(shapes):
   log=subprocess.check_output([str(p),*s.split(),str(e),'0',str(Path(td)/'w')],text=True,env={**os.environ,'CLIM':'1000000'})
   m=re.search(r'solutions (\d+) survivor (\d+) reasons ([0-9 ]+) csp (\d+) exact occurring count (\d+)',log)
   assert m and int(m[2])==int(m[5])==0,(i,e,log)
   total+=int(m[1]);cnt+=int(m[3].split()[-1])
  print(f'e={e}: 18 shapes, {total} inner boards, {cnt} integral rejections, no survivors',flush=True)
  assert total==expected
 print('PASS: every true 016 angle-five pair has a true 022 difference with two independent shores')
