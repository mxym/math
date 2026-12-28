"""Cold recompute the two marked positive edge inventories in the unrestricted 221 chart."""
from fractions import Fraction as F
from math import floor
import base64,gzip,hashlib,io,json,sys,tarfile,zipfile
from pathlib import Path
def canon(q,n):
 out=[]
 for s in (-1,1):
  x=F(s*q+9*s,20);xi=-floor(x);h=-floor(s-2*x);qq=s*q+2*xi
  nn=n+36*xi**2+4*xi*(7*s+2*s*q)-22*qq*h+99*h**2
  out.append([qq-9*h,nn,s+2*xi+h,s+2*xi+h])
 return min(out)
def main():
 top=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
 part=top/'2026-12-23-rank38-four-family-overlap-2986'
 blob=base64.b64decode(b''.join((part/('rank38-four-families.zip.b64.%02d'%i)).read_bytes() for i in range(13)))
 with zipfile.ZipFile(io.BytesIO(blob)) as z:d=gzip.decompress(z.read('atlas.json.gz'))
 assert hashlib.sha256(d).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
 atlas=json.loads(d)
 arch=top/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
 assert hashlib.sha256(arch.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(arch) as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
 for j,n,coeff in [(468,28,{118:-119196,134:8600}),(471,30,{114:-119196,123:-2838,124:-26488,125:946,126:9460,127:-25542,128:15136,129:3784,130:-5676,131:59598,132:3784,133:-4730,134:13244,135:60544,136:-75680,220:-1222232})]:
  k=canon(2,n); assert k==canon(0,n-8)==[-7,n+55,2,2] and raw[j]==[1,'W',k] and [1,'C',k] not in raw
  z=dict(atlas['ie'])['atom'+str(j)];assert len(z)==138
  v=[693*344*F(x) for x in z[:-1]]+[0]*83+[693*344*F(z[-1])]
  assert len(v)==221 and {i:x for i,x in enumerate(v) if x}==coeff
 print('PASS E228=238392 a468 and J230=238392 a471 including all 221 coefficients.')
if __name__=='__main__':main()
