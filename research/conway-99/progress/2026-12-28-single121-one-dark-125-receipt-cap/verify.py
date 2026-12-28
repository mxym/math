"""Cold replay: all genuine125 seven-minority hosts, then literal integer prices on every terminal panel."""
from pathlib import Path
import argparse,base64,gzip,hashlib,json,os,runpy,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent
def main():
 a=argparse.ArgumentParser();a.add_argument('--native',type=Path,default=D.parent/'2026-12-28-single121-occupied-dark-026-125-invoice'/'native.py');a.add_argument('--jobs',type=int,default=1,choices=(1,2,3));x=a.parse_args()
 with tempfile.TemporaryDirectory()as td:
  w=Path(td);facts=runpy.run_path(str(D/'cores.py'))['generate'](x.native.resolve(),w/'strong.hpp')
  exe=w/'census';subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++17','-I',str(w),str(D/'census.cpp'),'-o',str(exe)],check=True)
  def run(e):
   out=subprocess.run([str(exe),str(e)],capture_output=True,text=True,check=True).stdout.splitlines()
   shapes=[list(map(int,l.split()[1:]))for l in out if l.startswith('panel ')];tab=[l for l in out if l.startswith('e ')];tops=[l for l in out if l.startswith('ALL ')]
   expect=[[4,2,0,0],[3,2,2,0,0],[0,0,0]]
   assert [int(l.split()[-1])for l in tab]==expect[e]and len(tops)==1 and int(tops[0].split()[2])==max(expect[e])
   n=[int(l.split()[7])for l in tab];assert n==[[61540,35829,19400,9687],[12232,4381,1378,394,91],[42,6,1]][e]
   assert all(len(z)==67 and len(set(z[1:33]))<=10 for z in shapes)and len(shapes)==len(set(tuple(z)for z in shapes))
   print('e',e,'b-bounds (e=2: exterior-tail extraction)',expect[e], 'sorted debit tables',n, '32-point rows',len(shapes),flush=True);return shapes
  with ThreadPoolExecutor(x.jobs)as ex:sg=list(ex.map(run,range(3)))
  assert not sg[0]and not sg[1]and len(sg[2])==143
  price=json.loads(gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(D.glob('price-*.b64'))))))
  pr={tuple(v):(n,pr[0],pr[1])for v,n,pr in price};assert len(pr)==len(price)==143
  s=runpy.run_path(str(D/'tail.py'))['check'](sg[2],pr,facts);print('exact tail: boards/columns/minimum positive gap',*s,flush=True)
if __name__=='__main__':main()
