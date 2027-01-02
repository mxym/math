from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib, subprocess,runpy,sys,platform
p=Path(__file__).resolve().parent
up=Path(sys.argv[1])if len(sys.argv)>1 else p.parent/'2027-01-02-rank40-fano-twenty-nine'
make=runpy.run_path(str(p/'atlas.py'))['make']
batches=[([24,33,45,3,72,3,3],(0,0)),([24,0,11,2,74,5],(12965,375923)),([24,11,33,2,74,4],(114956,7488051))]
with TemporaryDirectory()as t:
 t=Path(t);f=t/'finite';make(up,f);print('atlas',hashlib.sha256(f.read_bytes()).hexdigest(),flush=True)
 cmd=['g++','-std=c++17','-O3']
 if platform.machine()in('x86_64','amd64'):cmd+=['-mpopcnt']
 subprocess.run(cmd+[str(p/'cover.cpp'),'-o',str(t/'cover')],check=True)
 for par,(leaves,nodes)in batches:
  proc=subprocess.Popen([str(t/'cover'),*map(str,par)],stdin=f.open('rb'),stdout=subprocess.PIPE,text=True);got=[]
  for line in proc.stdout:
   print(line.rstrip(),flush=True);w=line.split();assert len(w)==11 and w[0]=='case'
   r=list(map(int,w[1:]));assert r[1]==par[5] and r[-1]==0;got.append(r)
  assert proc.wait()==0 and [r[0]for r in got]==list(range(par[1],par[2]));assert tuple(got[-1][-3:-1])==(leaves,nodes)
 print('PASS 24=0 (regular three or a four/five center); F<=23',flush=True)
