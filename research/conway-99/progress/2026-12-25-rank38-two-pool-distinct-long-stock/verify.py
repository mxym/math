from pathlib import Path
from fractions import Fraction as F
import base64,gzip,hashlib,importlib.util,json,sys,math,itertools
def main():
  p=Path(__file__).resolve().parent; at,src=map(Path,sys.argv[1:3])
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

  # Only these unconditional old supplemental rows can be read in the five certificates.
  R['mat80']=U+F(11,9)*J
  R['actualPrismRoot']=79878*o+2*b[6]-104*D-84*ar['G014']
  an=sum(a.values());M0=T+B
  pr=json.loads(gzip.decompress(base64.b64decode((p/'prices.b64').read_bytes())))
  expected={'all20','all21','noT21','noT24','no18'};assert set(pr)==expected
  ans={}
  for tag in sorted(pr):
    rr=R.copy();kk=K.copy();rec=pr[tag]
    if tag=='no18':
      rr.update(ncap=-n18,pairCap=-n18/2-an,mixCap=-sum(x.values()));target=M0
    else:
      if tag.startswith('noT'):kk.update(absT=T,noang3=b[3])
      lam=int(tag[-2:]);target=an+lam*M0
    acc=0*o;seen=set()
    for side,nm,v in rec['rows']:
      assert (side,nm)not in seen;seen.add((side,nm));v=F(v)
      if nm.startswith('pp18/'):
        k=int(nm.split('/')[1]);rr[nm]=2*an-(2*k-1)*n18+k*k*o
      if nm.startswith('tur6/'):
        k=int(nm.split('/')[1]);rr[nm]=an-a[0]-k*n18+3*k*(k+1)*o
      if side=='i':assert v>0;acc+=v*rr[nm]
      else:assert side=='e';acc+=v*kk[nm]
    val=F(rec['value']);assert len(acc)==221 and acc==target-val*o;ans[tag]=val
    print(tag,len(seen),'rows;',val,flush=True)
  assert math.ceil(ans['no18'])==59553
  fn=Path(sys.argv[3]);bb=fn.read_bytes()
  assert hashlib.sha1(b'blob '+str(len(bb)).encode()+b'\0'+bb).hexdigest()=='fe38b24a572aa689ba346d0677a35ec56dddd081'
  sp=importlib.util.spec_from_file_location('wedge',fn);w=importlib.util.module_from_spec(sp);sp.loader.exec_module(w)
  w.verify_psd();w.finite_checks()
  specs=json.loads((p/'spectral.json').read_text());assert set(specs)=={'whole','abs18','high','seven'};co={}
  for name,dct in specs.items():
    sp0=list(map(F,dct['sp']));w.weights=list(map(F,dct['w']));keys=dct['keys'];miss=name!='whole'
    assert dct['miss']==miss and dct['p']=='out' and len(w.weights)==7 and len(keys)==len(sp0)
    assert min(w.weights+sp0)>=0 and all(isinstance(l,int)and l>=0 and w.K[k][1]==(-1)**l for l,k in keys)
    assert len({(l,k)for l,k in keys})==len(keys) and all((l,k)!=(0,'I')for l,k in keys)
    ta={}
    for t,u,ab in ((7,7,(1,2,4)),(7,8,(0,1,2,3,4,6)),(8,8,(0,1,2,3,4,5,6,8))):
      for h in set(ab+tuple(-v for v in ab)):
        if miss and(t,u,h)==(7,7,-4):continue
        q=t+u-h;ta[q]=max(ta.get(q,0),(1+(h==0))*w.wcoef(t,u,h))
    sl=[]
    for ip in range(20):
      if miss and ip==17:continue
      for c in [2+ip%7]+([0]if ip%7==5 and ip!=19 else[1]if ip%7==2 else[]):
        r=26-ip;ticket=1 if r<=14 else F(1,2)if r<=16 else F(1,3)if r==17 else 0
        sl.append(ticket-sum(z*w.harmonic(ip,l)*w.K[k][c]for z,(l,k)in zip(sp0,keys))-w.lin(r)-ta.get(r,0))
    s=min(sl);dd=s+sum(sp0)+sum(z*h for z,h in zip(w.weights,[8,0,F(32,3),134,156,272,F(460*461,26)]))
    assert len(sl)==25-int(miss) and s>0 and (s,dd)==tuple(map(F,(dct['s'],dct['d'])))
    co[name]=(s,dd);print(name,'spectral cells',len(sl),'PASS',flush=True)
  # Integer arithmetic, including the fact that the pair count is a triangular number.
  def ratceil(a,b):return -((-a)//b)
  def trigmin(q):
    if q<1:return 0
    i=(1+math.isqrt(1+8*q))//2
    return i*(i-1)//2 if i*(i-1)//2>=q else i*(i+1)//2
  def envelope(names):
    rr=[(int(n[-2:]),ans[n].numerator,ans[n].denominator)for n in names]
    s,d=co['whole'];aa=s.numerator*d.denominator;bb=d.numerator*s.denominator;cc=2*s.denominator*d.denominator
    def qt(m):return ratceil(aa*m*m-bb*m,cc)
    h=90000;assert 2*aa*h>bb and qt(h)>1000000
    return min((max(0,qt(m))+trigmin(max(ratceil(v-i*m*j,j)for i,v,j in rr)),m)for m in range(h+1))
  assert envelope(['all20','all21'])==(331971,49286)
  assert envelope(['noT21','noT24'])==(537316,50547)
  def lo(k,quantity):
    s,d=co[k];assert 2*s*quantity>d
    return math.ceil((s*quantity**2-d*quantity)/2)
  assert [lo('abs18',59553),lo('high',69080),lo('high',75649),lo('seven',89493),lo('seven',96443)]==[593770,994091,1323879,2163642,2659572]
  print('PASS disjoint physical output lower bounds 331971, 537316, 593770, 1323879; conditional 994091, 2163642, 2659572')
if __name__=='__main__':main()
