from pathlib import Path
from collections import Counter
from tempfile import TemporaryDirectory
import os,runpy,subprocess,json,gzip,base64,hashlib
D=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def rep():
 G=runpy.run_path(str(D/'native.py'));halves=runpy.run_path(str(D/'halves.py'));Q=runpy.run_path(str(D/'partition.py'))
 ref=json.loads((D/'manifest.json').read_bytes());aa=gzip.decompress(base64.b64decode(b''.join((D/f'prices-part-{i:02d}').read_bytes() for i in range(4)).strip(),validate=True));assert sha(aa)==ref['sha'];allprices=json.loads(aa)
 cs=Counter();ng=0;nc=0;min1=None
 with TemporaryDirectory()as td:
  exe=Path(td)/'boards';subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(D/'boards.cpp'),'-o',str(exe)],check=True)
  for key in halves['keys'](G):
   z=subprocess.run([str(exe)],input=halves['data'](G,key),capture_output=True,check=True)
   out=z.stdout.decode().splitlines();assert sha(z.stdout)==ref['boards'][key];print(z.stderr.decode().strip(),flush=True)
   table={}
   for l in out:
    n,m,*rows=l.split();assert n==key and len(rows)==23;mask=int(m);digest=sha(l.encode())[:16];assert digest not in table
    sz,cols=Q['columns'](l,G['res']);table[digest]=(mask,sz,cols)
   for ep in range(2,6):
    for em in range(2,6):
     if ep!=5 and em!=5:continue
     targets={k for k,(mask,sz,c)in table.items()if mask>>(4*(ep-2)+em-2)&1}
     if not targets:continue
     groups=allprices.pop(key+'-'+str(ep)+str(em));obs=set()
     for group,(gap,weights)in groups:
      assert not(obs&set(group)) and len(group)==len(set(group));obs.update(group)
      for h in group:
       mask,sz,c=table[h];cap=(ep,ep,em,em);n=sum(all(v<=w for v,w in zip(z[2],cap)) for z in c);Q['audit'](sz,c,ep,em,(gap,n,weights));nc+=n
      min1=gap if min1 is None else min(min1,gap);ng+=1
     assert targets==obs;cs[ep,em]+=len(targets)
   print('fully paid',key,len(out),flush=True)
 assert not allprices and (ng,nc,min1)==tuple(ref['summary']) and {f'{a}{b}':n for(a,b),n in cs.items()}==ref['cells']
 print('PASS',dict(cs),'exact mother/e cells;',ng,'certificate groups;',nc,'columns; minimum gap',min1)
if __name__=='__main__':rep()
