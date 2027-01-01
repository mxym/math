"""Strict full-graph near-pair test; rerunnable front, shard and aggregation. No LP/SAT solver."""
from pathlib import Path
import os,sys,argparse,subprocess,hashlib,json,ctypes.util,importlib.util
here=Path(__file__).resolve().parent
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb')as f:
  for d in iter(lambda:f.read(1<<20),b''):h.update(d)
 return h.hexdigest()
def rows(p):
 with open(p,'rb')as f:return sum(1 for _ in f)
def run(exe,inn,out,log,args=()):
 with open(inn,'rb')as fi,open(out,'wb')as fo,open(log,'wb')as lg:subprocess.run([str(exe),*map(str,args)],stdin=fi,stdout=fo,stderr=lg,check=True)
def front(t,cap,pr,one):
 sys.path.insert(0,str(cap));sys.path.insert(0,str(pr));os.chdir(t)
 from core import make,canon26,blocks
 import allports
 verify=importlib.util.spec_from_file_location('one_private_search',one/'verify.py');u=importlib.util.module_from_spec(verify);verify.loader.exec_module(u)
 if True:
  cc=os.environ.get('CXX','g++')
  for q,s in [('near26save',cap/'near26save.cpp'),('near26mask',cap/'near26mask.cpp'),('near39full',cap/'near39full.cpp'),('nearcanon39',cap/'nearcanon39.cpp'),('search',one/'search.cpp')]:
   z=[cc,'-O3','-std=c++17',str(s),'-o',str(t/q)]
   if q=='search':
    for l in ('lapack','blas'):
     w=ctypes.util.find_library(l);assert w;z.append('-l:'+w if w.startswith('lib')and'.so'in w else '-l'+l)
   subprocess.run(z,check=True)
  cov=make();assert len(cov)==144
  run(t/'near26save','near26hosts.raw','near26.complete','26.log');canon26(cov)
  run(t/'near26mask','/dev/null','near26masks.raw','26mask.log')
  assert sha('near26.complete')=='e9af956352e4fe606eb0db86caa74250bea4e60505eed8f841cc31339585535e'
  with open('ports.raw','w')as out:
   c=0
   for i,h,j,K,ms,F in blocks():
    for fr in allports.meet(K,ms):
     print(json.dumps([i,h,j,fr],separators=(',',':')),file=out);c+=1
   assert c==54762
  # Pipe physical boards directly into the canonicalizer (about 600MB of scratch saved).
  with open('ports.raw','rb')as fi,open('full.log','wb')as f1,open('canon.log','wb')as f2,open('canonical.raw','wb')as out:
   gen=subprocess.Popen([str(t/'near39full')],stdin=fi,stdout=subprocess.PIPE,stderr=f1)
   try:subprocess.run([str(t/'nearcanon39')],stdin=gen.stdout,stdout=out,stderr=f2,check=True)
   finally:gen.stdout.close()
   assert gen.wait()==0
  assert Path('canon.log').read_text().splitlines()[-1]=='TOTAL 1615362 409347'
  assert sha('canonical.raw')=='91611dd3da35a3d909d8d9f4b7d08611f1e565f58e1f98540b319f977f4954bb'
  assert u.realfilter('canonical.raw','positive.raw')==(409347,107419)
  assert sha('positive.raw')=='1230f88d8102756a49d2eea6ac71594255c16f37160da57243ad05275d6beaec'
  from core import A,D
  roles=[sum(not(A[i]&sum(1<<j for j in spec)) for i in priv)for spec,ff,priv in D.values()];assert roles==[1,0,1,2,2,2]
  s1=rest=0;out=[open('in.%02d'%j,'wb')for j in range(32)]
  with open('positive.raw','rb')as f:
   for l in f:
    h=int(l.split()[1])
    if (roles[h//24]==1)!=(roles[h//4%6]==1):s1+=1
    else:out[rest%32].write(l);rest+=1
  for o in out:o.close()
  assert(s1,rest)==(7009,100410);print('Physical front PASS: 54,762 joint pairs of pole neighbourhoods; 1,615,362 labelled -> 409,347 physical orbit representatives -> 107,419; exactly-one subset 7,009; other 100,410.')
