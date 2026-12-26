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
 R.update(Epos=E,j3max=3*o-J,j5min=J-5*o,uleft=U-o,dleft=d-o,s63=63*o-S)
 K.update(j4=J-4*o,u0=U,d0=d,g14=ar['G014'])
 R['newspreadA5']=A-5107*o-560*S+187*E-1155*J-110*U-(10*J-30*o)/2-29*(3*J-12*o-d)
 for k in [4,5,6,7,8]:
  sq=(2*k+1)*J-k*(k+1)*o
  R['newspreadA'+str(k)]=A-5107*o-560*S+187*E-1155*J-110*U-(sq-J)/2-29*(3*J-12*o-d)
 R.update(s77=77*o-S,s98=98*o-S,u2=U-2*o,d2=d-2*o,s4=U+d-4*o,j6=J-6*o)
 K.update(j5=J-5*o,u1=U-o,d1=d-o)
 obj=st[26]+ar['G337']
 jobs=[('six',['j6'],[],11689,106),('fiveSlack',['s4'],['j5'],11688,118),('fiveTight',['s63'],['j5'],12183,117),('fourOneZero',['s77'],['j4','u1','d0'],12398,117),('fourTwo',['u2'],['j4'],11688,113),('fourBoth',['uleft','dleft'],['j4'],11688,117),('fourOneDefect',['s98'],['j4','u0','d1'],11706,117),('fourTwoDefect',['d2'],['j4','u0'],11689,111)]
 for name,il,el,bound,count in jobs:
  forbiddenI={'s63','s77','s98','s4','j6','u2','d2','uleft','dleft','j3max','j5min'}-set(il)
  forbiddenE={'j4','j5','u0','u1','d0','d1','g14'}-set(el)
  total=0*o;seen=set()
  for ty,k,mult in pf[name]['rows']:
   assert (ty,k) not in seen;seen.add((ty,k));w=F(mult)
   if ty=='i':assert w>0 and k not in forbiddenI;total+=w*R[k]
   else:assert ty=='e' and k not in forbiddenE;total+=w*K[k]
  val=F(pf[name]['value'])
  assert total==obj-val*o and len(seen)==count and len(o)==221 and bound-1<val<=bound
  print('PASS',name,count,'rows, 221 original coordinates:',bound)
 for z,want in [(-1,1),(0,2),(1,3)]:
  sq=F(31,5)+(9-F(3+14*z,5))**2/(23-F(5,4)-F((7*z-1)**2,20))
  assert 21//(sq-2)==want
 assert 21//(1+F(256,87))==5 and 24*24>21*24+70
 assert 7*7*F(21,5)>21*7+14*3
 assert 6*6*F(21,5)>21*6+14
 print('PASS physical group projections and square-cost caps.')
if __name__=='__main__':
 main(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),json.loads(gzip.decompress(Path(sys.argv[3]).read_bytes())))

