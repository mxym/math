from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,tarfile,gzip,json

def inv(path,can,rows,o):
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(path)as t:d=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))
 ids={(ty,k,tuple(z)):i for i,q in enumerate(d['raw'])if isinstance(q,list)for ty,k,z in [q]}
 def get(ty,q,n,V,part):
  E=({(0,1)}if ty==1 else {(0,1),(1,2),(0,2)})
  sig=tuple(can(q,n,E,V));ii=ids.get((ty,'W',sig));j=ids.get((ty,'C',sig));zz=0*o
  if ii is None:assert j is None;return zz
  assert(j is not None)==((9*n-11*q*q)%7==0)
  w=rows['atom'+str(ii)];c=rows['atom'+str(j)]if j is not None else zz
  return c if part=='native' else 344*w-343*c
 def one(n,part):
  r={};z=0*o
  for lab,v in [('all',None),('P',1),('D',-2)]:
   r[lab]=sum((get(1,4,n,(a,b),part)for a,b in product(range(-2,3),repeat=2)if v is None or a==v),z)*(1 if v is None else 99)
  r['tau']=231*get('T3',4,n,(-1,-1,-1),part)
  if n==46:assert r['P']+r['D']==r['all']
  else:assert r['P']==r['D']==z
  return r
 return {(n,part):one(n,part)for n in [44,46]for part in ['actual','native']}
