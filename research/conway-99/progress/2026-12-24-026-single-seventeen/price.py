from pathlib import Path
import sys,json,hashlib
from fractions import Fraction as F
import importlib.util
def main():
 rawpath=Path(sys.argv[2]);src=rawpath.read_bytes()
 assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
 sp=importlib.util.spec_from_file_location('fixed',rawpath);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
 m.FZ=False;m.BZ=True;m.assume10=True;m.ms20=None;m.obj='20'
 R,K,aux,_=m.cone(Path(sys.argv[1]),0,F(0));ar,D,N,a,b,x,vs,L,o=aux
 K['true026abs']=L[26]-4*ar['G121'];K['no16']=D
 R['marklim']=112*o-ar['G014']
 R['T73']=73*ar['G121']-a[5]
 R['T17singlepairs']=16*a[5]+110*ar['G121']-2*sum(tr.count(26)*v for (tr,k),v in vs.items() if isinstance(tr,tuple) and 26 in tr)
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
 cert=json.loads(Path(sys.argv[3]).read_text())
 for key,v,Lb,Ub in [('maxN',-N,-6314,-6313),('min121',ar['G121'],1264,1265)]:
  z=cert[key];ch=v*0;seen=set();nr=ne=0
  for s,k,p in z['rows']:
   assert (s,k) not in seen;seen.add((s,k));p=F(p)
   if s=='R':
    assert p>0;ch+=p*R[k];nr+=1
   else:
    assert s=='K';ch+=p*K[k];ne+=1
  out=F(z['value']);assert ch==v-out*o and Lb<out<Ub
  print('PASS',key,'coefficients',len(v),'positive,eq',nr,ne,'actual exact bound',out)
if __name__=='__main__':main()