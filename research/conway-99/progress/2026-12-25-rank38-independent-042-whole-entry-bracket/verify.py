from pathlib import Path
from fractions import Fraction as F
import base64,gzip,hashlib,importlib.util,json,sys,math,itertools
def main():
  p=Path(__file__).resolve().parent; at,src=map(Path,sys.argv[1:])
  b=src.read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
  sp=importlib.util.spec_from_file_location('base38',src);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
  m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
  R,K,(ar,D,n18,a,b,x,vs,L,o),_=m.cone(at,0,F(0))
  S=ar['C123']-99*o;E=693*R['atom770'];U=ar['C028']/2-6*S+E;N=6*S-E;J=ar['C222'];A=ar['C042']/2
  g=ar['G121'];T=L[26]-4*g;B=ar['G337'];M=L[26]+B;H=L[20];L24=L[24]
  R['Fano112']=112*o-ar['G014'];R['121all']=2772*o-g;R['s14']=S-E;R['9cover']=U-2*J+9*o
  R['123price']=16*(16*D+18*n18+2*T+B)-934812*o-40*D-20*T-B-21*(2772*o-g)-24*H-(54*ar['G222']+36*ar['G226']+9*ar['G335']+6*ar['G333']+9*ar['G444'])-F(30,7)*(ar['G123']-99*o)
  th=693*R['atom3803'];ps=295218*R['atom912']-96*S+10*E;r=693*R['atom486']-26*S+6*E+2*th+4*ps
  K['eqpsi']=ps-8316*R['atom3090']
  R.update(Psi=ps,edgeMax=10*U-r,edgeMin=r+2*E-2*ps,rawlin=10*U-r-10*(2*J-9*o))
  qq=A-5107*o-560*S+132*E-14*th-27*ps-1155*J;R['rawedgebase']=qq-140*U+3*r
  for k in range(47):
    sq=(2*k+1)*J-k*(k+1)*o;nv=F(5,18)*sq-F(3,2)*J
    R['mat8'+str(k)]=U-nv
    old=A-5107*o-560*S+187*E-1155*J-110*U-(sq-J)/2-29*nv
    R['newNeg'+str(k)]=old;R['newTheta'+str(k)]=old-14*th+28*E
    R['strong'+str(k)]=qq-110*U-(sq-J)/2-29*nv
    R['rawh8'+str(k)]=10*U-r-10*nv;R['rawnet'+str(k)]=qq-139*U+F(29,10)*r-(sq-J)/2
  costs={'allS':(-S,-261),'allM':(M+300*D+1000*L24,11618),'mixM':(M,11685),'mixS':(-S,-142),'mixNet':(M-H-2*N-5*U,10536),
         'trueLow':(B,74065),'trueHigh':(-B,-106247),'trueJ':(-J,-8),'trueD':(-D,-697),
         'rawLow':(B,88754),'rawHigh':(-B,-106140),'rawJ':(-J,-4),'rawDmin':(D,214),'rawDmax':(-D,-624)}
  pr=json.loads(gzip.decompress(base64.b64decode((p/'prices.b64').read_text())));assert set(pr)==set(costs)
  for name,(v,fl) in costs.items():
    k=K.copy()
    if name.startswith('mix'):k.update(no16=D,No24=L24)
    if name.startswith(('true','raw')):
      k.update(abs18=n18,absT=T)
      for t,u in vs.items():
        if isinstance(t[0],tuple)or t[0]in('a','x','c','cx','obl'):k['abs18/'+str(t)]=u
    if name.startswith('raw'):k['abs26']=L[26]
    d=pr[name]; acc=0*o;seen=set()
    for t,key,c in d['rows']:
      c=F(c);assert (t,key)not in seen;seen.add((t,key))
      if t=='i':assert c>0;acc+=c*R[key]
      else:assert t=='e';acc+=c*k[key]
    r0=F(d['value']);assert fl<r0<fl+1 and len(v)==221 and acc==v-r0*o
    print(name,str(r0))
  # Independent arithmetic check for every local degree-bin allocation:
  assert math.comb(99,3)-231-8316-49896==98406
  for shape in [(1,1,1,1),(2,1,1)]:
    ps=int(max(shape)==2);ds=list(shape)+[0]*(17-len(shape))
    for bins in itertools.product(range(3),repeat=len(shape)):
      if any(bins.count(k)>n for k,n in enumerate((4,12,1))):continue
      ks=list(bins)+[k for k,n in enumerate((4,12,1))for _ in range(n-bins.count(k))]
      pos=[2+d-k for d,k in zip(ds,ks)]
      n00=30+sum(math.comb(a,2)for a in pos)
      nu=sum(4-a for a,k in zip(pos,ks)if k==1)
      w=sum(d for d,k in zip(ds,ks)if not k)
      assert (86+ps+n00+nu)==2*(78+w+ps)
  assert 244+30+78==352 and 13-5==8 and 26+1==27
  assert math.ceil(F(74066,4158))==18 and math.ceil(F(88755,4158))==22 and 10537-8428==2109
  print('PASS 14 exact 221-coordinate witnesses, independent triple and true-edge checks.')
if __name__=='__main__':main()
