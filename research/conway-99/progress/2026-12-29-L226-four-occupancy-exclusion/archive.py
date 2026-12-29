"""Portable ASCII fallback for the bit-identical gzip certificates."""
from pathlib import Path
import base64,hashlib,sys
ROOT=Path(__file__).resolve().parent
GZ={'prices.json.gz':('4fa64dec116f4e1b9833cb33d4a954f9f0d24616dbfa695a39abc29ac9bb491b',7),
    'tail.json.gz':('355b1b90c6f0adb867592614b7059989ec00bd696bf29dabd380f4a334fab020',2)}
def load_archive(n):
 sha,m=GZ[n];p=ROOT/n
 if p.exists():data=p.read_bytes()
 else:
  txt=b''.join((ROOT/(n+'.%02d.b64'%i)).read_bytes() for i in range(m))
  data=base64.b64decode(b''.join(txt.split()),validate=True)
 if hashlib.sha256(data).hexdigest()!=sha:raise ValueError(n+' gzip SHA-256 mismatch')
 return data
if __name__=='__main__':
 for n in GZ:
  data=load_archive(n);(ROOT/n).write_bytes(data);print(n,len(data),GZ[n][0])
