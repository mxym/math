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
 obj=st[26]+ar['G337']
 for name,extraI,extraE,bound,count in [('j4tight',['s63'],['j4','u0','d0','g14'],12907,96),('j3max',['j3max'],[],11700,101),('j5min',['j5min'],[],11686,106),('j4U',['uleft'],['j4'],11685,113),('j4d',['dleft'],['j4'],11686,113)]:
  forbiddenI={'s63','j3max','j5min','uleft','dleft'}-set(extraI)
  forbiddenE={'j4','u0','d0','g14'}-set(extraE)
  total=0*o;seen=set()
  for ty,k,mult in pf[name]['rows']:
   assert (ty,k) not in seen;seen.add((ty,k));w=F(mult)
   if ty=='i':assert w>0 and k not in forbiddenI;total+=w*R[k]
   else:assert ty=='e' and k not in forbiddenE;total+=w*K[k]
  val=F(pf[name]['value'])
  assert len(o)==221 and len(seen)==count and bound-1<val<=bound
  assert total==obj-val*o
  print('PASS',name,len(seen),'rows, 221 original exact coordinates, integer lower bound',bound)
 def cap(m):
  best={(0,0):0};c=[20,18,15,12,6,0]
  for _ in range(14):
   nxt={}
   for (f,l),h in best.items():
    for r in range(6):
     g=f+(r==5)
     if g>2 or (g==2 and m>2) or (g and m>7):continue
     k=(g,l+min(m,c[r]))
     nxt[k]=max(nxt.get(k,-1),h+r)
   best=nxt
  return m+max(h for (g,l),h in best.items() if l>=12*m)
 assert [cap(j) for j in range(22)]==[58,59,60,60,61,62,63,63,58,57,57,57,58,57,56,53,50,47,44,41,38,35]
 print('PASS local physical caps; all 22 inventories, S<=63.')
if __name__=='__main__':
 main(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),json.loads(gzip.decompress(Path(sys.argv[3]).read_bytes())))

