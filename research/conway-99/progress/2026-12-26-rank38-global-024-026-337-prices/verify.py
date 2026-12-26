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
 m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24';m.read=lambda path,h:raw[path.name]
 R,K,(ar,D,N,a,b,x,vs,L,o),_=m.cone(Path('.'),0,F(0))

 g=ar['G121'];B=ar['G337'];T=L[26]-4*g;H=L[24];J=ar['C222'];S=ar['C123']-99*o;E=693*R['atom770'];U=ar['C028']/2-6*S+E;A=ar['C042']/2
 c=F(1732,27)
 R['trueT']=T;R['fullGcap']=1386*o+H-g;R['native024split']=2*a[6]-vs[((20,24,28),1)]
 R['red17T']=17*D+c*T-a[10]
 R['redcostT']=16*a[10]+19*c*T-2*sum(tr.count(16)*v for (tr,k),v in vs.items() if isinstance(tr,tuple))
 R['low339']=ar['C339']-231*o-22*J-S-E
 for k in (8,16):
  sq=(2*k+1)*J-k*(k+1)*o;n8=F(5,18)*sq-F(3,2)*J
  R['newNeg'+str(k)]=A-5107*o-560*S+187*E-1155*J-110*U-(sq-J)/2-29*n8
 assert len(o)==221 and len(cert)==3
 assert [p for p,z in cert]==[[200,1],[350,25],[100,30]]
 # independent finite arithmetic used by the physical row
 assert pow(10,5,7)*106%7==5 and 5 not in {i*i%7 for i in range(7)} and 32**2>26*20
 assert 3*F(2,5)*53<c and 3464==54*c
 for (al,bl),receipt,threshold,weights in [(p,z,k,sz) for (p,z),k,sz in zip(cert,[594,967,621],[(93,41),(93,41),(92,33)])]:
  target=B+al*H+bl*T;acc=0*o;nr=ne=0;seen=set()
  for ty,k,t in receipt['rows']:
   assert (ty,k) not in seen;seen.add((ty,k));w=F(t);assert w
   if ty=='i':assert w>0;acc+=w*R[k];nr+=1
   else:assert ty=='e';acc+=w*K[k];ne+=1
  val=F(receipt['value']);assert acc==target-val*o and threshold-1<val<=threshold and (nr,ne)==weights
  print('PASS',al,bl,':',nr,'positive +',ne,'equalities, all 221 exact, integer lower bound',threshold)
if __name__=='__main__':
 replay(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),json.loads(Path(sys.argv[3]).read_text()))
