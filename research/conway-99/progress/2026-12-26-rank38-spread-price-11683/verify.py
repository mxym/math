from pathlib import Path
from fractions import Fraction as F
import gzip,hashlib,io,json,sys,types,zipfile
def main(zdata,bdata,pf):
 assert hashlib.sha256(zdata).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
 assert hashlib.sha1(b'blob '+str(len(bdata)).encode()+b'\0'+bdata).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
 z=zipfile.ZipFile(io.BytesIO(zdata)); tab={}
 for fn,h in [('atlas.json.gz','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'),('unres.json.gz','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7')]:
  raw=gzip.decompress(z.read(fn));assert hashlib.sha256(raw).hexdigest()==h;tab[fn]=json.loads(raw)
 m=types.ModuleType('base');exec(compile(bdata,'pinned_base.py','exec'),m.__dict__)
 m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24';m.read=lambda path,h:tab[path.name]
 R,K,(ar,D,n18,a,b,x,vs,st,o),_=m.cone(Path('.'),0,F(0))
 S=ar['C123']-99*o; E=693*R['atom770']; U=ar['C028']/2-6*S+E; J=ar['C222']; A=ar['C042']/2; d=ar['C339']-231*o-22*J-S-E
 K.update(no16=D,No24=st[24]);R.update(Upos=U,low339=d,newspread=U+d-3*J+12*o)
 R['newspreadA4']=A-5107*o-560*S+187*E-1155*J-110*U-(8*J-20*o)/2-29*(3*J-12*o-d)
 obj=st[26]+ar['G337']; total=0*o; restored=0*o; seen=set(); slope={}
 for ty,k,w in pf['rows']:
  assert (ty,k) not in seen;seen.add((ty,k));v=F(w)
  if ty=='i':assert v>0; total+=v*R[k];restored+=v*R[k]
  else:
   assert ty=='e';total+=v*K[k]
   if k in ('no16','No24'):slope[k]=-v
   else:restored+=v*K[k]
 val=F(pf['value']);assert 11682<val<11683 and len(o)==221 and len(seen)==104
 assert total==obj-val*o and 0<slope['no16']<120 and 0<slope['No24']<3517
 assert restored==obj+slope['no16']*D+slope['No24']*st[24]-val*o
 for j in range(5,44):
  assert j*(j-1)//2-(j*j//4)>=3*j-12
  if j<6:continue
  for e in range(1,j*(j-1)//2-(j*j//4)+1):
   m0=j*j//4+e
   assert 4*m0*m0-j*j*m0>3*j*(2*e-1)
 print("PASS: 104 price rows, all 221 original rational coordinates, exact two-absence and restored whole-rank prices:",val,slope)
if __name__=='__main__':
 main(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),json.loads(Path(sys.argv[3]).read_text()))
