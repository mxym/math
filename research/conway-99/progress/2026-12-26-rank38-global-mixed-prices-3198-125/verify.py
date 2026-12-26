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
 t0,t1=vs[((20,24,28),1)],vs[((20,24,28),0)]
 u0,u1=vs[((22,22,28),1)],vs[((22,22,28),0)]
 R['77native']=77*H-t0
 R['Kprime24']=24*a[6]-t1-8*t0
 R['Kprime22']=50*a[7]-3*u1-24*u0
 R['nob5']=-b[5];R['nob8']=-b[8]
 for j,(p,th,sz) in enumerate(zip(cert,[3198,123,125],[(85,6),(86,3),(93,21)])):
  target=B+T+100*H if j==0 else H
  if j==2:R['64noT']=64*H-t0
  rows=R.copy();eq=K.copy()
  if j: eq.update({'noT':T,'noB':B})
  val=F(p['value']);acc=0*o;use=0*o;count=[0,0];seen=set();rb=rt=F(0)
  for ty,k,s in p['rows']:
   w=F(s);assert (ty,k) not in seen;seen.add((ty,k));assert w
   if ty=='i':
    assert w>0;acc+=w*rows[k];use+=w*rows[k];count[0]+=1
   else:
    assert ty=='e';acc+=w*eq[k];count[1]+=1
    if k=='noB':rb=-w
    elif k=='noT':rt=-w
    else:use+=w*eq[k]
  assert tuple(count)==sz and acc==target-val*o and F(th-1)<val<=th
  assert use==target+rb*B+rt*T-val*o
  if j==1:assert 0<22*rb<=1 and 0<22*rt<=35 and 2705<22*val<=2706
  if j==2:assert 0<22*rb<=1 and 2746<22*val<=2747
  print('PASS',sz,'all 221 coordinates; bound',val,'restored coefficients',rb,rt)
if __name__=='__main__':
 replay(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),json.loads(Path(sys.argv[3]).read_text()))
