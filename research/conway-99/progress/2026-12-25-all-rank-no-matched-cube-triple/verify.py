"""Rebuild no triple of real matched cubes: independent finite C++17 replay."""
from pathlib import Path
import sys,subprocess,tempfile
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from frames import boards
from concurrent.futures import ThreadPoolExecutor
M=boards();assert len(M)==36
with tempfile.TemporaryDirectory()as w:
 exe=Path(w)/'cube-check'
 subprocess.run(['c++','-std=c++17','-O3',str(D/'enumerate.cpp'),'-o',str(exe)],check=True)
 def job(job):
  i,a=job
  proc=subprocess.run([str(exe)],input=' '.join(map(str,(i,*a)))+'\n',text=True,capture_output=True,check=True)
  x,y,z=proc.stdout.strip().split('|');assert int(x)==i
  p=list(map(int,y.split()));assert len(p)==3 and min(p)>0
  st=list(map(int,z.split()));assert len(st)==5 and st[3]==0
  return st
 with ThreadPoolExecutor(max_workers=4)as ex:rows=list(ex.map(job,enumerate(M)))
t=list(map(sum,zip(*rows)));assert t[:4]==[3030559,162333,545167,0],t
print('PASS all 36 frames: bag triples / two-sign admissible / complete 75x24 exterior profiles / unresolved / preliminary illegal:',t)
