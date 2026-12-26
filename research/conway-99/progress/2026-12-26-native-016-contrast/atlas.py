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

 R['121hard']=2772*o-ar['G121']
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
 
 for key in ('123price','fprice'):R.pop(key,None)
 return R,K,ar,D,N,a,b,x,vs,L,o
def cone(data,base,domain):
 R,K,ar,D,N,a,b,x,vs,L,o=replay(data,base,None)
 g=ar['G121'];B=ar['G337'];T=L[26]-4*g;H=L[24];E=a[5]
 V=vs[(20,26,26),0];Y=vs[(22,24,26),0];r=vs[(16,26,30),0]
 M=2*r+4*V+2*Y
 E26=238392*R['atom478']-12*g;Hat=2860704*R['atom2813'];C=238392*R['atom3703']
 R['hatB']=B-Hat;R['hat2T']=2*T-Hat;R['E26-C-2hat']=E26-C-2*Hat;R['8T-E26']=8*T-E26;R['10T-E26-2hat']=10*T-E26-2*Hat;R['10T-C-4hat']=10*T-C-4*Hat;R['4B-C-2hat']=4*B-C-2*Hat
 if 'B' in domain:K['B absent']=B
 if 'D' in domain:
  K['D absent']=D
  for i,v in x.items():K['abs16x'+str(i)]=v
  for i,v in b.items():K['abs16b'+str(i)]=v
  for (tr,k),v in vs.items():
   if isinstance(tr,tuple) and 16 in tr:K['abs16'+str((tr,k))]=v
  K['E10']=a[10]
 if 'T' in domain:
  K['T absent']=T;K['V0']=V;K['Y0']=Y
  R['noT64']=64*H-vs[(20,24,28),1]
  R['9g']=9*g-E;R['2E-K']=2*E-M
  for j in (1,2):R['mT'+str(j)]=M-2*j*E+3*j*(j+1)*g
  if 'D' in domain:R['3g']=3*g-E
 else:
  restrict='D' in domain;lim=22 if restrict else 48;cap=2 if restrict else 4
  k0=len(o);lim4=3 if restrict else 6
  binlist=[(0,n) for n in range(cap+1)]+[(j+1,n)for j in range(5)for n in range(1+(lim4 if j==4 else lim))]
  if 'H' in domain and not restrict: raise ValueError
  Z=type(o)
  def h(f):return Z([F(0)]*k0+[F(f(i,n)) for i,n in binlist])
  def l(z):return Z([*z]+[F(0)]*len(binlist))
  R={k:l(v) for k,v in R.items()};K={k:l(v) for k,v in K.items()};o,D,N,B,T,H,E,V,Y,r,M,g=map(l,[o,D,N,B,T,H,E,V,Y,r,M,g])
  K['smass']=h(lambda j,n:j==0)-3*g;K['umass']=h(lambda j,n:j>0)-T
  K['E26 actual']=h(lambda j,n:2*max(0,j-1))-l(E26)
  R['e4active']=h(lambda j,n:0 if j in (0,1,2) else (2 if j in (3,4) else int(n==0)))-l(Hat)
  R['b3 actually positive']=h(lambda j,n:2<=j<=4)-l(b[3])
  
  K['moment1']=h(lambda j,n:n)-E;K['moment2']=h(lambda j,n:n*(n-1))-M
  for i,n in binlist:R['h/'+str((i,n))]=h(lambda j,m:j==i and m==n)
  Us=h(lambda j,n:(j>0)*n*(n-1)//2);Ss=h(lambda j,n:(j==0)*n*(n-1)//2)
  # Actual X=single/unit boxes, Z=unit/unit, R_s and R_u partition R.
  if restrict:
   K['noRedBalance']=Ss+Us-2*V-Y
   R['V-Ss']=V-Ss
  else:
   R['R+V-Ss']=r+V-Ss
   R['Q4each']=V-h(lambda j,n:j==0 and n==4)
   R['UnitInc']=Us-Y-V
   R['singleRedIndependent']=r-h(lambda j,n:(j==0)*( (n//2)*((n//2)-1)+(n%2)*(n//2)))
  R['Y+Vunit']=Us-Y-V
 return R,K,{'D':D,'B':B,'T':T,'N':N,'H':H,'g':g},o
def target(rows,form):return sum((F(k)*rows[key] for key,k in form.items()),next(iter(rows.values()))*0)
def check(data,base,cert):
 R,K,f,o=cone(data,base,cert['domain'])
 acc=0*o;used=set();pos=0
 for ty,k,v in cert['rows']:
  w=F(v);assert (ty,k) not in used and w;used.add((ty,k))
  if ty=='i':assert w>0;acc+=w*R[k];pos+=1
  else:assert ty=='e';acc+=w*K[k]
 val=F(cert['value']);assert acc==target(f,cert['form'])-val*o
 print('PASS',cert['domain'],cert['form'],len(o),'original + actual bin coordinates,',len(used),'rows',pos,'positive',val,'integer ≥',-(-val.numerator//val.denominator))
if __name__=='__main__':
 check(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),json.loads(Path(sys.argv[3]).read_text()))
