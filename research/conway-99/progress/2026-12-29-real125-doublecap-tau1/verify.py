"""Rebuild all C=2 layouts, audit every labelled orbit and verify every projected nonnegative-column integer price."""
import json,base64,gzip,subprocess,sys,hashlib,os,shutil
from pathlib import Path
from tempfile import TemporaryDirectory
P=Path(__file__).resolve().parent
raw=gzip.decompress(base64.b64decode((P/'prices.json.gz.b64').read_bytes()));prices=json.loads(raw)
with TemporaryDirectory()as tmp:
 os.chdir(tmp)
 for f in ('mother.cpp','proj.cpp','quotient.py'):shutil.copy(P/f,f)
 for name in ('mother','proj'):subprocess.run(['c++','-O2','-std=c++17',name+'.cpp','-o',name],check=True)
 with open('layouts.txt','wb')as h:subprocess.run(['./mother'],stdout=h,check=True)
 records=Path('layouts.txt').read_text().splitlines()
 assert len(records)==1516 and all(r.startswith('T 1 ')for r in records[:1324])and all(r.startswith('T 2 ')for r in records[1324:])
 subprocess.run([sys.executable,'quotient.py'],check=True)
 orbits=[list(map(int,l.split()))for l in Path('orbits.txt').read_text().splitlines()];orbits=[o for o in orbits if o[0]>=1324]
 assert sorted(i for o in orbits for i in o)==list(range(1324,1516))
 assert set(prices)=={str(o[0])for o in orbits}and len(orbits)==26
 colnum=0;rmin=None
 for ora in orbits:
  v=prices[str(ora[0])];assert all(type(t)==int for t in v)
  with open('layouts.txt','rb')as inp:ls=subprocess.check_output(['./proj',str(ora[0]),'1'],stdin=inp).splitlines()
  m,n=map(int,ls[0].split());b=list(map(int,ls[1].split()));assert m==len(v)==len(b)and n==len(ls)-2
  for line in ls[2:]:
   z=0
   for e in line.split():
    r,x=map(int,e.split(b':'));z+=x*v[r]
   assert z>=0
  gap=-sum(a*t for a,t in zip(b,v));assert gap>0;rmin=min(gap,rmin)if rmin else gap;colnum+=n
 print('PASS: 192 labelled two-cap layouts; 26 exact classes;',colnum,'nonnegative columns, least strict gap',rmin)
