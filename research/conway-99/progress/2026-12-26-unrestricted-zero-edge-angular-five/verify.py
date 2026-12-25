from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
from pathlib import Path
import argparse,os,re,subprocess,sys
d=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--jobs',type=int,default=2);arg=parser.parse_args()
assert 1<=arg.jobs<=18
shapes=subprocess.check_output([sys.executable,'-IB',str(d/'shapes.py')],text=True).strip().splitlines()
assert len(shapes)==18 and len(set(shapes))==18
with TemporaryDirectory() as td:
 p=Path(td)/'v';subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(d/'verify.cpp'),'-o',str(p)],check=True)
 def replay(x):
  j,s=x;cmd=[str(p),*s.split(),'0','0',str(Path(td)/('omitted'+str(j)))]
  log=subprocess.check_output(cmd,text=True,env={**os.environ,'ELIM':'1000000'});m=re.search(r'nodes (\d+) solutions (\d+) survivor (\d+) reasons ([0-9 ]+) visits (\d+) maxorder (\d+)',log)
  assert m and int(m[3])==0,(j,log)
  co=list(map(int,m[4].split()));a,b,h=map(int,(m[1],m[2],m[5]));assert len(co)==6 and sum(co)==b and not co[0]
  print(f'shape {j:02} inner={b} extension={co[-1]} visits={h} order={m[6]}',flush=True)
  return b,co[-1],h,int(m[6])
 with ThreadPoolExecutor(arg.jobs) as pool:out=list(pool.map(replay,enumerate(shapes)))
 n=sum(x[0]for x in out);k=sum(x[1]for x in out);nodes=sum(x[2]for x in out);far=max(x[3]for x in out)
 assert(n,k)==(5497,4401)
 print('PASS: unrestricted zero-edge angular-five 016 pair: 18/5497/4401, all extensions refuted.',nodes,far,flush=True)
