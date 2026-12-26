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

 assert len(o)==221
 t0,t1=vs[((20,24,28),1)],vs[((20,24,28),0)]
 u0,u1=vs[((22,22,28),1)],vs[((22,22,28),0)]
 R['77native']=77*H-t0
 R['Kprime24']=24*a[6]-t1-8*t0
 R['Kprime22']=50*a[7]-3*u1-24*u0
 R['nob5']=-b[5];R['nob8']=-b[8]

 kk=[F(z,408061960) for z in [7042727,-8501261,29025243,-24045249,-24045249,29025243,-8501261,408061960,408061960]]
 for s0 in (20,22):
  res=a[18-s0//2];Aq=18-F(s0,4)
  for (tr,i),z in vs.items():
   if not isinstance(tr,tuple) or s0 not in tr:continue
   t=list(tr);t.remove(s0);s=F(t[1]-t[0],4);rc=s/Aq;j=rc.numerator*pow(rc.denominator,-1,7)%7
   if i and 28 in t:
    assert j in (1,6);j=7 if j==1 else 8
   res+=2*tr.count(s0)*kk[j]*z
  R['kernel%d_6_0'%s0]=res

 # True three absences, not raw cost 26; kernel rows just above use L[20],L[22] and their respective pair terms.
 K['noB']=B
 K['true026abs']=L[26]-4*ar['G121'];K['no16']=D
 R['121hard']=2772*o-ar['G121'];R['T88']=88*ar['G121']-a[5]
 R['T22pairs']=21*a[5]-2*sum(tr.count(26)*v for (tr,k),v in vs.items() if isinstance(tr,tuple) and 26 in tr)
 for (tr,k),v in vs.items():
  if isinstance(tr,tuple) and 16 in tr:K['abs16@'+str((tr,k))]=v
 K['E10zero']=a[10]
 for z,v in x.items():K['sx'+str(z)]=v
 for z,v in b.items():K['sb'+str(z)]=v
 cc={3:vs['c',3],4:vs['c',4],10:vs['c',10]}
 # Complete harmonic-lift normalization, including reused finite quadratic test vectors.
 def lift(phi,degree):
  def weight(t):return F(1) if degree==0 else F(t,18)
  row=N*phi['same+']+sum(2*weight(t)*phi[t%7]*at for t,at in a.items())
  for t,c in cc.items():row+=2*weight(t)*(phi['same+' if t%7==4 else 'same-']-phi[t%7])*c
  return row
 R['F18/1']=lift(m.anglephi(3,0,(0,1,-1,0)),0)
 R['F18/3']=lift(m.anglephi(0,1,(0,1,1)),1)
 def mul(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[1]*b[0]+a[0]*b[1])
 def add(a,b):return a[0]+b[0],a[1]+b[1]
 def neg(x):return tuple(-v%7 for v in x)
 def rel(x,y):return 'same+' if x==y else 'same-' if neg(x)==y else m.D(x,y)
 keys=['same+','same-',*range(7)]
 for mode in (0,1,2):
  one=F(1);zero=F(0);fn=lambda a,b=0:(F(a),F(b))
  if mode==0: vals=[fn(i) for i in [1,1,0,0,F(1,48),F(-1,48),F(-1,48),F(1,48),0]]
  elif mode==2:vals=[fn(i) for i in [1,1,F(1,25),F(-1,25),0,F(1,50),F(1,50),0,F(-1,25)]]
  else:vals=[fn(1),fn(-1),fn(0),fn(0,F(1,50)),fn(0),fn(F(-1,50)),fn(F(1,50)),fn(0),fn(0,F(-1,50))]
  val=dict(zip(keys,vals));p={}
  for c,y in m.reps().items():
   co={}
   for (n,i,j),v in m.scan(c).items():
    if n==4:co[i,j]=v
   for w in {m.X,neg(m.X),y,neg(y)}:
    k=m.D(m.X,w),m.D(w,y);co[k]-=1
    k=rel(m.X,w),rel(w,y);co[k]=co.get(k,0)+1
   assert all(v>=0 for v in co.values())
   s=fn(0)
   for (k,l),v in co.items():s=add(s,mul(fn(v),mul(val[k],val[l])))
   p[c]=s
  lam=p['same+'];assert lam[1]==0 and lam[0]>0
  assert all(p[c]==mul(lam,val[c])for c in keys)
  if mode==1:assert F(140,99)**2<2
  phi={c:j-k*F(140,99) for c,(j,k) in val.items()}
  R[['BA0:3','BA1:8','BA0:0'][mode]]=lift(phi,mode%2)
  print('finite symmetric projector',mode,'square multiplier',lam[0],'all 9 pair relations')
 
 # Native 042 and exact edge charges, transcribed by named form from the previously published whole-rank ledger.
 th=693*R['atom3803'];ps=295218*R['atom912']-96*S+10*E
 r=693*R['atom486']-26*S+6*E+2*th+4*ps
 K['eqpsi']=ps-8316*R['atom3090'];R['Psi']=ps;R['edgeMax']=10*U-r
 qq=A-5107*o-560*S+132*E-14*th-27*ps-1155*J
 R['rawedgebase']=qq-140*U+3*r
 sq=J;nv=F(5,18)*sq-F(3,2)*J
 R['newNeg0']=A-5107*o-560*S+187*E-1155*J-110*U-(sq-J)/2-29*nv
 R['rawnet0']=qq-139*U+F(29,10)*r-(sq-J)/2
 R['22red']=22*T+73*g+vs[((16,26,30),0)]-a[5]
 R['oneDouble55']=55*g-a[5]

 # Scope: D=0 only, no other support excluded; true T and B are unrestricted.
 K.pop('noB');K.pop('true026abs')
 for k in ('123price','fprice','oneDouble55','T88','T22pairs'):R.pop(k,None)
 for key in ('nob5','nob8'):R.pop(key,None)
 return R,K,ar,a,vs,L,o
def cone(zdata,base):
 R,K,ar,a,vs,L,o=replay(zdata,base,None)
 Z=type(o);F0=F(0);I=[(j,n)for j,cap in enumerate((2,12,22))for n in range(cap+1)];h=len(I)
 def lift(v):return Z((*v,*([F0]*h)))
 def shape(fn):return Z([F0]*221+[F(fn(j,n)) for j,n in I])
 R={k:lift(v)for k,v in R.items()};K={k:lift(v)for k,v in K.items()};O=lift(o);g=lift(ar['G121']);T=lift(L[26])-4*g;B=lift(ar['G337'])
 P=lift(2*sum(tr.count(26)*v for (tr,i),v in vs.items() if isinstance(tr,tuple) and 26 in tr))
 for i in range(3):K['hmass%u'%i]=shape(lambda j,n:j==i)-[3*g,g,T][i]
 K['hmoment1']=shape(lambda j,n:n)-lift(a[5]);K['hmoment2']=shape(lambda j,n:n*(n-1))-P
 for i,n in I:R['h/%u/%u'%(i,n)]=shape(lambda j,m:j==i and m==n)
 C=shape(lambda j,n:(j==0 and n==2)+((j==1)*max(0,n-10)))
 Xd=shape(lambda j,n:(j==1)*max(0,n-10))
 Kuu=shape(lambda j,n:(j==2)*n*(n-1));Euu=shape(lambda j,n:(j==2)*n)
 R['Vmix']=lift(vs[(20,26,26),0])-C;R['Umix']=Kuu-2*C;R['Uedge']=5*Euu-2*Xd
 return R,K,B,T,O
def check(archive,gen,receipt):
 R,K,B,T,O=cone(archive,gen);c=receipt['coef'];target=B+c*T
 if receipt.get('Tonly',False):K['B absent']=B;target=T
 total=O*0;seen=set();positive=0
 for kind,key,string in receipt['rows']:
  assert (kind,key)not in seen;seen.add((kind,key));w=F(string);assert w
  if kind=='i':assert w>0;total+=w*R[key];positive+=1
  else:assert kind=='e';total+=w*K[key]
 v=F(receipt['value']);assert total==target-v*O
 print('PASS',len(O),'original 221 + 39 disjoint bin census columns',len(seen),'rows',positive,'positive; exact',v,'integer lower',-(-v.numerator//v.denominator))
if __name__=='__main__':
 check(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),json.loads(Path(sys.argv[3]).read_text()))
