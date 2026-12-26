"""Standalone exact all-221 check; pass the manifest's original source.zip and base.py."""
from fractions import Fraction as F
from pathlib import Path
import gzip,hashlib,io,json,sys,types,zipfile
def replay(zdata,base,cert):
 assert hashlib.sha256(zdata).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
 assert hashlib.sha1(b'blob '+str(len(base)).encode()+b'\0'+base).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
 raw={};z=zipfile.ZipFile(io.BytesIO(zdata))
 for k,h in [('atlas.json.gz','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'),('unres.json.gz','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7')]:
  v=gzip.decompress(z.read(k));assert hashlib.sha256(v).hexdigest()==h;raw[k]=json.loads(v)
 m=types.ModuleType('base');exec(compile(base,'base.py','exec'),m.__dict__)
 m.FZ=False;m.BZ=True;m.assume10=True;m.ms20=None;m.obj='24';m.read=lambda path,h:raw[path.name]
 R,K,(ar,D,N,a,b,x,vs,L,o),_=m.cone(Path('.'),0,F(0))
 g=ar['G121'];K['no24']=L[24];K['no026']=L[26]-4*g
 for (tr,k),v in vs.items():
  if isinstance(tr,tuple) and 24 in tr:K['no24box'+str((tr,k))]=v
 R['red17']=17*D-a[10]
 R['rdpair']=16*a[10]-2*sum(tr.count(16)*v for (tr,k),v in vs.items() if isinstance(tr,tuple))
 assert len(o)==221
 acc=0*o;seen=set();nr=ne=0
 for ty,k,q in cert['rows']:
  assert (ty,k) not in seen;seen.add((ty,k));w=F(q);assert w
  if ty=='i':assert w>0;acc+=w*R[k];nr+=1
  else:assert ty=='e';acc+=w*K[k];ne+=1
 val=F(cert['value']);assert acc==g-val*o
 assert (nr,ne)==(74,30) and 1386<1602<val<1603
 print('PASS:',nr,'positive +',ne,'equalities, all',len(o),'coordinates; g >=',val,'> 1386')
if __name__=='__main__':
 replay(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),json.loads(Path(sys.argv[3]).read_text()))
