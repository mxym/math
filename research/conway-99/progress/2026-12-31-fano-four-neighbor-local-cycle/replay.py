from pathlib import Path
from subprocess import run,PIPE
from tempfile import TemporaryDirectory
from sys import argv,executable
import re,hashlib
D=Path(__file__).resolve().parent
old=Path(argv[1]).resolve() if len(argv)>1 else D.parent/'2026-12-31-fano-station-seven-cap'
srcs=('quick.cpp','rows.cpp','last.cpp')
srcsha=['ccde8445f7e9897b4f88304d2c1f23ccf5047a689bbe29ab47633236af550f6a', '5234d160c7c4b5ab9b5b7baa823113afd88ed14b9f11bc74cb4e2dc376355cd8', '652325c3f3baed882a90a63a17c8c8cda251a21251841b9ae107c659c0091e09']
def sha(x):return hashlib.sha256(x).hexdigest()
with TemporaryDirectory() as d:
 T=Path(d)
 r=run([executable,'-IB',str(D/'roots.py'),'--emit'],stdout=PIPE,stderr=PIPE,check=True);data=r.stdout
 assert r.stderr.decode().strip()=='counts 19 14 1966' and len(data.splitlines())==1966
 for (src,h,flags,expect) in zip(srcs,srcsha,((512,),(1024,1000),(20000,4000)),((1966,92),(92,13),(13,0))):
  b=(old/src).read_bytes()
  assert sha(b)==h,(src,sha(b),h)
  s=re.sub(r'\b8\b','5',re.sub(r'\b16\b','10',b.decode())).replace('k!=74','k!=53')
  (T/'s.cpp').write_text(s);run(['g++','-O3','-std=c++17',str(T/'s.cpp'),'-o',str(T/'engine')],check=True)
  r=run([str(T/'engine'),*map(str,flags)],input=data,stdout=PIPE,stderr=PIPE,check=True)
  assert len(data.splitlines())==expect[0] and len(r.stdout.splitlines())==expect[1];data=r.stdout
  print(src,r.stderr.decode().strip(),flush=True)
 print('PASS: no actual rooted four-cycle with both opposite weak contacts singleton.')
