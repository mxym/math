from pathlib import Path
from itertools import combinations
import gzip,json,subprocess,tempfile,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gen import reps
from anchor import model
from oneprep import sbasis
HERE=Path(__file__).resolve().parent

import base64,hashlib,lzma
_PACK=None
def load(k):
 global _PACK
 if _PACK is None:
  files=sorted(HERE.glob('certificates.*.b64'))
  data=base64.b64decode(''.join(p.read_text().strip()for p in files),validate=True)
  assert hashlib.sha256(data).hexdigest()=='80ed531645c232207c8504ca3d5a92b8584bbecbb40aa8e8804ac04b0c1c005a'
  it=iter(lzma.decompress(data))
  def u():
   x=s=0
   for v in it:
    x|=(v&127)<<s
    if not v&128:return x
    s+=7
   raise ValueError('truncated')
  def sint(x):return x//2 if x%2==0 else -(x//2)-1
  def obj():
   tag=next(it)
   if tag==0:return None
   if tag==1:return sint(u())
   if tag<=4:return 'NTC'[tag-2]
   if tag==5:return [obj()for i in range(u())]
   assert tag in(6,7);n=u();j=0;z={}
   for _ in range(n):
    j+=u();z[str(j)]=sint(u()) if tag==7 else obj()
   return z
  _PACK=dict(zip(('anchor_prices','one_prices','two_prices'),[obj()for _ in range(3)]))
  assert next(it,None)is None
 return _PACK[k]
def run():
 price=load('anchor_prices');one=load('one_prices');rowrows=[];nc=0
 for r in range(3):
  group=reps(r);assert len(price[r])==len(group)
  for j,((a,p,q),mu)in enumerate(group):
   md=model(a,p,q,r);cert=price[r][j]
   if cert is not None:
    assert md is not None;rows,b,_,_=md;pr={int(k):w for k,w in cert.items()}
    assert sum(b[k]*v for k,v in pr.items())<0
    assert all(sum(w*pr.get(k,0)for k,w in row)>=0 for row in rows);nc+=1;continue
   assert md is not None
   for side,m in sbasis(a,p,q,r,md):rowrows.append((r,j,a,p,q,m,*side))
 assert (nc,len(rowrows))==(561,6140)
 print("12: 602 orbits; 561 strict prices, 41 expanded; 6,140 labelled-orbit one-sided covers.",flush=True)
 with tempfile.TemporaryDirectory()as tt:
  exe=Path(tt)/'audit18'
  subprocess.run(['c++','-O2','-std=c++17',str(HERE/'audit18.cpp'),'-o',str(exe)],check=True)
  inputs=[]
  for j,r in enumerate(rowrows):
   p=one.get(str(j),{});inputs.append(' '.join(map(str,(j,*r,len(p),*(t for k,v in p.items()for t in (k,v))))))
  out=subprocess.check_output([str(exe)],input=('\n'.join(inputs)+'\n').encode())
  opens=list(map(int,out.split()));assert len(opens)==273 and len(one)==1718
  return rowrows,opens


def enc(tr):
 if tr=='C':return ['C']
 if isinstance(tr,dict):return ['P',str(len(tr)),*(str(k) for i,w in tr.items()for k in (i,w))]
 assert isinstance(tr,list)and tr;return ['B',str(len(tr)),*(s for z in tr for s in enc(z))]
def verify24(rows,op):
 two=load('two_prices');assert set(map(int,two))==set(op)
 with tempfile.TemporaryDirectory()as tt:
  exe=Path(tt)/'audit24'
  subprocess.run(['c++','-O3','-std=c++17',str(HERE/'audit24.cpp'),'-o',str(exe)],check=True)
  inputs=[]
  for j in op:
   p=two[str(j)];el=[str(x)for x in (j,*rows[j],len(p))]
   for k,t,tr in p:el.extend([str(k),t,*enc(tr)])
   inputs.append(' '.join(el))
  out=subprocess.check_output([str(exe)],input=(chr(10).join(inputs)+chr(10)).encode()).decode();print(out,flush=True)
  assert '273 parents, 97461 full physical signed boards; 77120 missing, 19639 interval, 54 star, 0 other margins; 637 strict prices, 11 actual extension trees' in out
 print("PASS: genuine 226 cannot pay a clean same-X collision. The genuine Hoffman 222 case is not excluded.")
if __name__=='__main__':verify24(*run())
