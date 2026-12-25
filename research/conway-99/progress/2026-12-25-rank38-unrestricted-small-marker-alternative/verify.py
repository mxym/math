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
  R['121all']=2772*o-g
  R['123price']=16*(16*D+18*n18+2*T+B)-934812*o-40*D-20*T-B-21*(2772*o-g)-24*H-(54*ar['G222']+36*ar['G226']+9*ar['G335']+6*ar['G333']+9*ar['G444'])-F(30,7)*(ar['G123']-99*o)
  th=693*R['atom3803'];ps=295218*R['atom912']-96*S+10*E;r=693*R['atom486']-26*S+6*E+2*th+4*ps
  K['eqpsi']=ps-8316*R['atom3090']
  R.update(Psi=ps,edgeMax=10*U-r,edgeMin=r+2*E-2*ps,rawlin=10*U-r-10*(2*J-9*o))
  qq=A-5107*o-560*S+132*E-14*th-27*ps-1155*J;R['rawedgebase']=qq-140*U+3*r

  R['tphysical']=T
  R['FanoCoc']=ar['G222']-ar['G014']
  R['realangle3']=T-b[3]
  cert=json.loads(gzip.decompress(base64.b64decode((p/'prices.b64').read_bytes())))
  # label: (unoriented 018 cutoff, 018 coefficient, 026 coefficient, additional 026 cutoff, floor)
  opt={'near':(1,0,0,1,75383),'six':(6,0,0,6,75220),'w31':(19,31,2,None,75416),'z18':(0,0,2,None,75416)}
  assert set(cert)==set(opt)
  for name,(k,alpha,beta,h,fl)in opt.items():
    rr=dict(R);rr.update(lowCap=k*o-n18,pairCap=F(k-1,2)*n18-sum(a.values()),mixCap=k*D-sum(x.values()))
    if h is not None:rr['lowT']=h*o-T
    target=B+alpha*n18+beta*T
    rec=cert[name];acc=0*o;seen=set()
    for kind,label,q in rec['rows']:
      coef=F(q);assert (kind,label)not in seen;seen.add((kind,label))
      if kind=='i':assert coef>0;acc+=coef*rr[label]
      else:assert kind=='e';acc+=coef*K[label]
    v=F(rec['value']);assert fl<v<fl+1 and len(acc)==221 and acc==target-v*o
    print(name,len(seen),'rows, exact:',v,flush=True)
  # Independent integer consequences; no membership of any particular entry.
  assert 4158*18==74844
  assert (75384-74844,75221-74844,75417-74844)==(540,377,573)
  assert 20*31>573 and 31*18<573<=31*19
  hoff_pairs=((1,1),(0,2),(3,6),(6,10),(9,14),(4,5),(7,9))
  assert all(max(x,y)>=4 for x,y in hoff_pairs if min(x,y)>=3)
  print('PASS four exact 221-coordinate whole-rank conditional witnesses; integer and midpoint checks')
if __name__=='__main__':main()
