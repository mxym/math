from fractions import Fraction as F
from pathlib import Path
import base64,gzip,hashlib,json,runpy,sys
path=Path(sys.argv[1])
src=path.read_bytes();assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='f3e566dcd77e807634d5f7d0c15bfb1946737f30'
R,K,ar,D,N,a,b,x,vs,L,o=runpy.run_path(str(path))['replay'](Path(sys.argv[2]).read_bytes(),Path(sys.argv[3]).read_bytes(),None)
c=json.loads(gzip.decompress(base64.b64decode(Path(sys.argv[4]).read_text().strip())))
acc=0*o;seen=set();ni=ne=0
for ty,k,v in c['rows']:
 assert (ty,k) not in seen;seen.add((ty,k));w=F(v);assert w
 if ty=='i':assert w>0;acc+=w*R[k];ni+=1
 else:assert ty=='e';acc+=w*K[k];ne+=1
val=F(c['value']);assert len(o)==221 and len(seen)==126 and acc==-ar['G444']-val*o and 62405 < -val < 62406
print('PASS: G444 <= 62405 at rank 38;',ni,'positive and',ne,'equality rows; exact rational upper',-val)