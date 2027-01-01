"""Rebuild the core tables and verify integral prices and independent RUP receipts."""
from pathlib import Path
import argparse,os,sys,tempfile,gzip,base64,subprocess,json,hashlib
from collections import Counter
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
if os.getenv('PYSAT_PATH'):sys.path.insert(0,os.environ['PYSAT_PATH'])
def go(w,kgen):
 import shutil
 w=Path(w).resolve();w.mkdir(exist_ok=True,parents=True);os.chdir(w)
 for f in ('strong34','maps168'):
  if here/f!=w/f:shutil.copyfile(here/f,w/f)
 for src,name in [('singleticket.cpp','singleticket'),('marked.cpp','marked'),('profile-paid.cpp','profile-paid'),('rupcheck.cpp','rupcheck')]:
  subprocess.run(['g++','-std=c++17','-O2',str(here/src),'-o',name],check=True)
 (w/'t0.dat').write_bytes(gzip.decompress(base64.b85decode((here/'t0.dat.gz.b85').read_text().strip())))
 import upstream
 A=[tuple(map(int,l.split()))for l in open('maps168')];assert len(set(A))==len(A)==168
 for x in A:
  assert sorted(x[:8])==sorted(x[8:])==list(range(8)) and x[0]==x[8]==0
  for a in range(8):
   for b in range(8):
    assert x[a]^x[b]==x[a^b] and ((x[a]&x[8+b]).bit_count()^(a&b).bit_count())%2==0
 G=[list(map(int,l.split()))for l in open('strong34')]
 assert G==[[i,*upstream.board(1,pair)]for i,pair in enumerate(upstream.canon(1))]and len(G)==34
 import frontaudit
 M=frontaudit.main(str(w));assert len(M)==len(set(q[0]for q in M))==128
 with open('t0.dat','rb')as f,open('single.dat','wb')as o:subprocess.run(['./singleticket'],stdin=f,stdout=o,check=True)
 assert hashlib.sha256(open('single.dat','rb').read()).hexdigest()=='3f1de9525c652025ef19a31f20d166362f326ea0bd6343bdbc068cf3ba1b3f26'
 with open('layout.raw','wb')as o,open('marked-runs.log','wb')as err:
  subprocess.run(['./marked','t0.dat','single.dat','strong34','maps168','0','34'],stdout=o,stderr=err,check=True)
 import core
 data=json.loads(gzip.decompress(base64.b85decode((here/'prices.json.gz.b85').read_text().strip())))
 q=sum(len(l.split())>0 for l in open('layout.raw'));assert q==147
 count=Counter();ind=0;sumr=0
 for h in range(34):
  B=core.catalogue(h,'layout.raw',False)
  for z in(0,1):
   assert all(t[4]==1 and t[6]==0 for t in B[z])
  seen=set();lookup={(z,t):(z,i)for z in range(2)for i,t in enumerate(B[z])}
  for z,i,t,orbit,c,receipt in data[str(h)]:
   t=tuple(t);assert t==B[z][i]
   oo={lookup[ex,core.tr(t,mp,z)]for mp in core.maps(h)for ex in (z^mp[2],)if(ex,core.tr(t,mp,z))in lookup}
   assert oo==set(map(tuple,orbit))and not oo&seen;seen|=oo
   if c is not None:
    m,Q,b,e=core.single(h,z,t);import numpy as np
    y=np.zeros(len(b),dtype=object)
    for a,v in c:assert y[a]==0 and (a<e or v>=0);y[a]=v
    assert sum(y*np.asarray(b,dtype=object))<0 and min(sum(y[a]*np.asarray(Q[a],dtype=object)for a in np.flatnonzero(y)))>=0
    count['integer']+=len(oo)
   else:
    prof,cuts,sha,expected=receipt
    n,sh,v=core.singlecase(h,z,i,t,cuts,here/'rups',kgen)
    assert n==prof and sh==sha and v.startswith('RUP verified ')and v.split()[:5]==expected.split()[:5]
    count['RUP']+=len(oo);ind+=1;sumr+=int(v.split()[-1])
  assert seen==set(lookup.values())
 assert count=={'integer':127,'RUP':20}and ind==10
 print('34 physical charts, both root roles; 147, 127 by integral prices, 20 by ten physical RUP orbits. PASS',flush=True)
 print('RUP additions checked',sumr)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--workdir');p.add_argument('--generate-proofs',action='store_true')
 a=p.parse_args()
 if a.workdir:go(a.workdir,a.generate_proofs)
 else:
  with tempfile.TemporaryDirectory()as d:go(d,a.generate_proofs)
