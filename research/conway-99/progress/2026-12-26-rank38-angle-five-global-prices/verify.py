from pathlib import Path
from fractions import Fraction as F
import base64,gzip,hashlib,importlib.util,json,sys,math,itertools,contextlib,io,tarfile,tempfile
def finite():
 # Direct projective sphere of norm TWO. No interchange of signed classes is required.
 from itertools import product
 V=[v for v in product(range(7),repeat=6) if sum(t*t for t in v)%7==2 and v<tuple((-t)%7 for t in v)]
 assert len(V)==8428
 def rel(x,y):
  if x==y:return 0
  j=sum(a*b for a,b in zip(x,y))%7;return 1+min(j,(-j)%7)
 x=V[0];rx=[rel(x,z)for z in V];counts=[rx.count(j)for j in range(5)]
 assert counts==[1,1225,2352,2400,2450]
 fam=[]
 for j in range(5):
  y=V[rx.index(j)];m=[[0]*5 for i in range(5)]
  for g,z in zip(rx,V):m[g][rel(y,z)]+=1
  assert list(map(sum,m))==counts
  fam.append(m)
 kernels=[list(map(F,r.split()))for r in ['1 1/25 0 1/50 -1/25','1 0 1/48 -1/48 0','1 -1/25 0 1/50 0','1 3/175 -1/42 -1/300 3/175']]
 Evals=[]
 for k in [[F(1)]*5]+kernels:
  sq=[sum(k[i]*k[h]*m[i][h] for i in range(5)for h in range(5)) for m in fam]
  assert sq[0]>0 and sq==[sq[0]*a for a in k]
  ev=sum(fam[0][3][j]*k[j]for j in range(5));assert [sum(m[3][j]*k[j]for j in range(5)) for m in fam]==[ev*a for a in k]
  Evals.append(ev)
 assert sorted(Evals)==[-50,-8,48,48,2400]
 print('8428 actual native norm-2 residue points; 4 rational positive kernels, tangent eigenvalues',list(map(int,Evals)),flush=True)
 return kernels
def triangle_arithmetic():
 from math import comb
 for m in range(1,25):
  for e in range(comb(m,2)+1):
   if 14*e>14*m+2*m*m:continue
   delta2=4*e-m*m
   if delta2<=0:continue
   assert 3<=m<=8 and e>=m
   if m>=6:assert 4*(6+4*(m-6)+comb(m-6,2))<=m*m
   # 3t >= 4e^2/m - me; hence 3t >= 4e-m^2 for e>=m.
   assert 4*e*e-m*m*e>=m*delta2
 assert all(3*m>=28 for m in (10,11,12))
 print('PASS distinct real triangle outputs for every positive bucket surplus; m>=10 suppressed by 3m>=28.')
def main():
  p=Path(__file__).resolve().parent
  exec(compile((p/'rank42.py').read_text(),str(p/'rank42.py'),'exec'),{'__name__':'__main__'})
  at,src,tar=map(Path,sys.argv[1:4]);sys.path.insert(0,sys.argv[4])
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
  kernels=finite()
  R['mat80']=U+F(11,9)*J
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
   for name,rec in table.items():
    if name.split('/')[0]!=scope:continue
    typ=name.split('/')[1];lam=int(name.split('/')[2]);rr=R.copy();kk=K.copy();kk['no8cube']=b[8];kk['no5cube']=b[5];rr.update(angle3andE=ee-2*b[3],angle3andM=8*T-ee-2*b[3])
    if scope=='noT':kk.update(noT=T,noA3=b[3])
    if typ=='low':
     if lam==0:kk['Bcutoff']=B
     else:rr['Bcutoff']=lam*o-B
    if scope=='no18':
     kk['no18']=n18
     for key,v in vs.items():
      if isinstance(key[0],tuple)or key[0]in('a','x','c','cx','obl'):kk['abs18/'+str(key)]=v
    u=ar['C028']/2;si=D-b[8]
    for i,k in enumerate(kernels):
     core=D/2+sum((b[j]*k[1+min(j%7,(-j)%7)]for j in b),0*o)
     for j,cap in enumerate([F(8,5)*D+F(2,5)*u,u+D/2+F(3,2)*n18,L[22],98406*rr['atom1023']]+([u+D/2] if scope=='no18' else [])):
      rr[f'certifiedProject/{i}/0/{j}']=core+(1-k[3])*u
    rhs=F(rec['value']);acc=0*o;seen=set()
    target=B+T+lam*n18 if typ=='mix' else (B+2*T+31*n18 if typ=='double' else 11*B+hh+60*T+280*n18)
    for side,label,num in rec['rows']:
     q=F(num);assert(side,label)not in seen;seen.add((side,label))
     if label.startswith('ge/'):
      j=label[3:];assert j.startswith('i:' if side=='i'else'e:')
      (rr if side=='i'else kk)[label]=sum((int(c)*R['atom'+str(h)]for h,c in geo[j].items()),0*o)
     if side=='i':assert q>0;acc+=q*rr[label]
     else:assert side=='e';acc+=q*kk[label]
    assert len(acc)==221 and acc==target-rhs*o
    floors={'all/mix/32': 58196, 'all/mix/100': 58318, 'all/mix/400': 58732, 'all/mix/1400': 59034, 'all/double/0': 69004, 'all/bad/0': 745473, 'no18/mix/0': 62051, 'no18/double/0': 76801, 'no18/bad/0': 844801, 'noT/mix/45': 69094, 'noT/mix/125': 69608, 'noT/mix/400': 70320, 'noT/mix/1600': 70578}
    assert set(table)==set(floors) and math.ceil(rhs)==floors[name]
    if typ=='low':
     cut=[(t,F(w))for t,k,w in rec['rows']if k=='Bcutoff'];assert len(cut)==1
     t,r0=cut[0];tau=-r0 if t=='e' else r0;new=rhs+tau*lam;assert tau>0
     print(name,'unconditional tariff and intercept',tau,new)
    print(name,len(seen),'integer bound',math.ceil(rhs),flush=True)
  print('PASS all',len(table),'original 221-coefficient certificates.')
if __name__=='__main__':main()
