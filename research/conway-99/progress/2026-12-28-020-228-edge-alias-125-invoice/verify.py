import base64,gzip,hashlib,io,json,sys,tarfile,zipfile
from fractions import Fraction as F
from pathlib import Path
from itertools import permutations
from math import floor
def canon(q,n):
 # Mark both ends of an edge +1, use both signs, then translate into the atlas fundamental domain.
 out=[]
 for s in (-1,1):
  # Solving [[1,1,-9],[3,-1,1],[-1,3,1]] v = [s*q,s,s] gives both first entries (s*q+9*s)/20, last entry (s−2x).
  v=F(s*q+9*s,20);xi=-floor(v);H=-floor(s-2*v)
  qq=s*q+2*xi;nn=n+46*xi**2+4*xi*(7*s+2*s*q)-10*xi**2-22*qq*H+99*H**2
  out.append([qq-9*H,nn,s+2*xi+H,s+2*xi+H])
 return min(out)
def main():
 top=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
 part=top/'2026-12-23-rank38-four-family-overlap-2986'
 dat=base64.b64decode(b''.join((part/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 with zipfile.ZipFile(io.BytesIO(dat))as z:d=gzip.decompress(z.read('atlas.json.gz'))
 assert hashlib.sha256(d).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
 a=json.loads(d)
 archive=top/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
 assert hashlib.sha256(archive.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(archive,'r:gz')as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
 k=canon(2,28);assert k==canon(0,20)==[-7,83,2,2] and raw[468]==[1,'W',k] and [1,'C',k]not in raw
 def vec(t):
  assert len(t)==138
  return [F(x)for x in t[:-1]]+[F(0)]*83+[F(t[-1])]
 E=[693*344*x for x in vec(dict(a['ie'])['atom468'])];N=vec(a['native']['G020']);U=[344*x for x in vec(a['native']['U228'])];sp=lambda v:{i:x for i,x in enumerate(v)if x}
 H=[x-y for x,y in zip(U,E)];L=[(x-y)/2 for x,y in zip(N,E)]
 B=[117*x-F(179,2)*y for x,y in zip(U,E)];b36=[36*x for x in B]
 assert sp(E)=={118:-119196,134:8600} and sp(U)=={127:344} and sp(N)=={134:344}
 assert sp(H)=={118:119196,127:344,134:-8600} and sp(L)=={118:59598,134:-4128}
 assert sp(B)=={118:10668042,127:40248,134:-769700} and sp(b36)=={118:384049512,127:1448928,134:-27709200}
 # Charge bounds and both orientations of the edgemap.
 assert 28+23-2*(7*2+4)==15<21 and 28+23+2*(-14+4)==31<33
 assert 20+23-2*14==15<21
 assert [69+2*(3*2-7*e)+28-2*(3*11)for e in range(4)]==[43,29,15,1]
 assert 36+28-2*22==20 and 36+20-2*14==28
 print('PASS actual 020/228 marked-edge alias atom468, 221-dim H and L and paid-34 upper vectors. Cost36:',sp(b36))
if __name__=='__main__':main()
