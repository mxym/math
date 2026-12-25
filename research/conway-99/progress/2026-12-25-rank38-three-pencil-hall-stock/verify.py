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
  R.update(units=U,psicap=E-ps,Psi=ps,edgeMax=10*U-r,edgeMin=r+2*E-2*ps,rawlin=10*U-r-10*(2*J-9*o))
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
  scopes={'all':22,'noT':32,'no18':18}
  assert set(scopes)==set(table)
  R['mat80']=U+F(11,9)*J
  nativeprice={}
  for scope,miss,ns in [('all',set(),526),('noT',{26},525),('no18',{18},514)]:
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
    assert sum(map(len,env['pro'].values()))==ns
    print('physical histograms',scope,ns,flush=True); geo=env['D']
   for name in [scope]:
    rr=R.copy();kk=K.copy()
    if scope=='noT':kk.update(noT=T,noA3=b[3])
    if scope=='no18':
     kk['no18']=n18
     for key,v in vs.items():
      if isinstance(key[0],tuple)or key[0]in('a','x','c','cx','obl'):kk['abs18/'+str(key)]=v
    target=B+T+scopes[scope]*(ar['G014']/2+D+n18);rec=table[name];rhs=F(rec['value']);acc=0*o;seen=set()
    for side,label,num in rec['rows']:
     q=F(num);assert(side,label)not in seen;seen.add((side,label))
     if label.startswith('ge/'):
      j=label[3:];assert j.startswith('i:' if side=='i'else'e:')
      (rr if side=='i'else kk)[label]=sum((int(c)*R['atom'+str(h)]for h,c in geo[j].items()),0*o)
     if side=='i':assert q>0;acc+=q*rr[label]
     else:assert side=='e';acc+=q*kk[label]
    assert len(acc)==221 and acc==target-rhs*o
    nativeprice[scope]=rhs
    print(scope,len(seen),'rational rows, supporting constant',rhs,flush=True)
  assert nativeprice=={'all':F(69038),'noT':F(9028728,101),'no18':F(69038)}
  spec={'whole': ['1216214268489596303/1908678078125000000000', '340974683616623505126549/15269424625000000000000'], 'abs18': ['343972058270067153/375191576500000000000', '1950438138201114721781/56278736475000000000'], 'high': ['106572527870834850809/112557472950000000000000', '4122529674628321113055259/112557472950000000000000'], 'seven': ['734178938445643697/750383153000000000000', '29420360551975296582347/750383153000000000000']}
  def poly(k,m):
   a,b=map(F,spec[k]);return max(0,math.ceil((a*m*m-b*m)/2))
  def envelope(f,lm,gs,lo,dk):
   v=nativeprice[f];s=scopes[f]
   vd=v.denominator*s
   gs=[tuple(map(F,spec[k]))for k in gs]
   qc=[]
   for a,b0 in gs:
    den=2*math.lcm(a.denominator,b0.denominator);aa=int(den*a/2);bb=int(den*b0/2);qc.append((aa,bb,den))
   hi=120000
   assert all(2*a*hi>b0 for a,b0 in gs)and max(poly(k,hi)for k in spec if tuple(map(F,spec[k]))in gs)>2_000_000
   cand=[]
   for m in range(lo,hi+1):
    k=max(dk,-((m*v.denominator-v.numerator)//vd));mid=math.comb(k,2)if k>=2 else 0
    high=max(0,*(-((bb*m-aa*m*m)//den)for aa,bb,den in qc))
    cand.append((high+mid,m,k))
   return min(cand)
  ws=['whole'];ab=['whole','abs18','high','seven']
  vals=[envelope('all',0,ws,0,0),envelope('noT',0,ws,0,0),envelope('no18',0,ab,59674,0),envelope('no18',0,ab,75649,62)]
  print('four separate physical-entry minima',vals,flush=True)
  assert [v[0]for v in vals]==[548128,897652,733376,1325770]
  print('PASS three complete scalar domains and four rank-38 joint-inventory envelopes (physical injection proved in README).')
if __name__=='__main__':main()
