from pathlib import Path
from fractions import Fraction as F
import base64,gzip,hashlib,importlib.util,json,sys,math,itertools,contextlib,io,tarfile,tempfile
def main():
  p=Path(__file__).resolve().parent; at,src,tar=map(Path,sys.argv[1:4]);sys.path.insert(0,sys.argv[4])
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
  # Each unoriented Fano pairs two different Hoffman cocliques, without reusing either end.
  R['FanoCoc']=ar['G222']-ar['G014']
  R['ecorr']=4*T-(238392*R['atom478']-12*g)/2

  R.pop('Fano112',None);R['121x24']=1386*o+L24-g;R['22red']=22*T+73*g+vs[((16,26,30),0)]-a[5];R['fprice']=R['123price']+F(30,7)*(ar['G123']-99*o)-30*ar['G014']
  R['realangle3']=T-b[3];R['tphysical']=T
  hh=2860704*R['atom2813'];cc=238392*R['atom3703'];ee=238392*R['atom478']-12*g
  R.update(hhB=B-hh,hhMax=2*T-hh,hhEdge=ee-2*hh,hhEdge4=10*T-ee-2*hh,dhUse=ee-cc-2*hh,dbhUse=4*B-cc-2*hh,eMax=8*T-ee)
  assert hashlib.sha256(tar.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
  table=json.loads(gzip.decompress(base64.b64decode((p/'prices.b64').read_bytes())))
  cases={'all_line':('all',n18+T,'zerofree',2851),'all_tangent':('all',n18+T,'cheapfree',2242),'third_line':('no18',T+n18,'zerofree',70576),'third_tangent':('no18',T+n18,'cheapfree',55422),'nob_long':('noB',sum(a.values())+22*T,None,1358550),'pure_max':('pure',-T,None,-118866),'pure_nowires':('pure',T+n18,'nobEdges',70894),'pure_nearE':('no18',ee,'cap',30748)}
  cases['rare335']=('no18',-ar['G335'],'massfree',-1)
  absent={'all':set(),'no18':{18},'noB':{337},'pure':{18,337}}
  ns={'all':526,'no18':514,'noB':508,'pure':496}
  assert set(table)==set(cases)
  ev={}
  for scope,miss in absent.items():
   active=[nm for nm,cs in cases.items()if cs[0]==scope]
   with tempfile.TemporaryDirectory()as td,tarfile.open(tar,'r:gz')as t:
    base=Path(td);(base/'shells.json.gz').write_bytes(t.extractfile('./shells.json.gz').read())
    script=t.extractfile('./geometry.py').read().decode().split("raw=json.load(gzip.open(root/'physical-rows.json.gz'))")[0]
    assert script.count('miss={18,26}')==1 and script.count('if not left and not tar:out.append(tuple(cur))')==1
    script=script.replace('miss={18,26}','miss='+repr(miss))
    if 337 in miss:
     cut='if not left and not tar:'+chr(10)+'     if at==(0,26) and abs(i)==1 and all(k in (-1,0,1) or not multiplicity for k,multiplicity in zip(vs,x)) and cur[vs.index(i)]>1:return'+chr(10)+'     out.append(tuple(cur))'
     script=script.replace('if not left and not tar:out.append(tuple(cur))',cut)
    env={'__file__':str(base/'geometry.py'),'__name__':'low_real'}
    with contextlib.redirect_stdout(io.StringIO()):exec(compile(script,str(base/'geometry.py'),'exec'),env)
    assert sum(map(len,env['pro'].values()))==ns[scope];geo=env['D']
   print(scope,'whole histograms',ns[scope],flush=True)
   for name in active:
    rr=R.copy();kk=K.copy();rec=table[name];target=cases[name][1];option=cases[name][2];rhs=F(rec['value'])
    assert math.ceil(rhs)==cases[name][3];ev[name]=rhs
    if 18 in miss:
     kk['no18']=n18
     for key,v in vs.items():
      if isinstance(key[0],tuple)or key[0]in('a','x','c','cx','obl'):kk['abs18/'+str(key)]=v
    if 337 in miss:kk['zeroB']=B
    if option=='cap':kk['zeroB']=B;rr['tmax']=70600*o-T
    if option=='nobEdges':kk['exc0']=ee
    acc=0*o;seen=set();slope=0
    for side,label,num in rec['rows']:
     q=F(num);assert(side,label)not in seen;seen.add((side,label))
     if option=='zerofree'and label=='zeroB':
      assert side=='e' and q<0;slope=-q;target=target-q*B;continue
     if option=='massfree'and label=='Mlim':
      assert side=='i' and q==F(84278,48439);slope=q;target=target+q*(B+T);rhs=rhs+59553*q;assert rhs==F(5018937748,48439);continue
     if option=='cheapfree'and label=='cheap':
      assert side=='i' and q>0;slope=q;target=target+q*B;rhs=rhs+10000*q;continue
     if label.startswith('ge/'):
      j=label[3:];assert j.startswith('i:' if side=='i'else'e:')
      (rr if side=='i'else kk)[label]=sum((int(c)*R['atom'+str(h)]for h,c in geo[j].items()),0*o)
     if side=='i':assert q>0;acc+=q*rr[label]
     else:assert side=='e';acc+=q*kk[label]
    assert len(acc)==221 and acc==target-rhs*o
    assert bool(slope)==(option in ('zerofree','cheapfree','massfree'))
    print(name,len(seen),'rows; actual lower fraction',rhs,'released cutoff tariff',slope,flush=True)
  # The spectral prices below are the unchanged published rational outputs of the two-shelf theorem.
  sd={'whole': ['1216214268489596303/1908678078125000000000', '340974683616623505126549/15269424625000000000000'], 'high': ['106572527870834850809/112557472950000000000000', '4122529674628321113055259/112557472950000000000000']}
  def qtar(name,m):
   s,d=map(F,sd[name]);return max(0,math.ceil((s*m*m-d*m)/2))
  assert qtar('high',70576)==1065603
  assert math.comb(2851,2)==4062675 and (30748+2)//3==10250
  s,d=map(F,sd['whole']);aa=s.numerator*d.denominator;bb=d.numerator*s.denominator;cc0=2*s.denominator*d.denominator
  def bound(t):
   lo=max(0,1358550-22*t)
   n=(1+math.isqrt(1+8*lo))//2
   if n*(n-1)//2<lo:n+=1
   return max(0,-((bb*t-aa*t*t)//cc0))+n*(n-1)//2
  assert min((bound(t),t)for t in range(110001))==(495453,52076) and 220000*aa>bb and qtar('whole',110000)>495453
  print('PASS four physical domains, nine exact 221-coordinate supporting prices, three represented-axis consequences.')
if __name__=='__main__':main()
