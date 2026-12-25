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
  case={'mass':B+T,'angle':D,'trade':42139*(B+T)-14544*ar['G333']-F(48439,2)*ar['G335'],'G121':ar['G121']}
  for k in ('G444','G014','G020','G226','G222','G228','G333'):case[k]=-ar[k]
  assert set(table)==set(case)
  calculated={}
  for scope,miss in [('no18',{18})]:
   active=list(case)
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
    assert sum(map(len,env['pro'].values()))==514;geo=env['D']
   print(scope,'514 regenerated station histograms',flush=True)
   for name in active:
    rr=R.copy();kk=K.copy();rec=table[name];target=case[name];rhs=F(rec['value'])
    kk['no18']=n18
    for key,v in vs.items():
     if isinstance(key[0],tuple)or key[0]in('a','x','c','cx','obl'):kk['abs18/'+str(key)]=v
    acc=0*o;seen=set();slope=0
    square=0; oldrhs=rhs
    rr['Mlim']=59553*o-(B+T)
    for side,label,num in rec['rows']:
     q=F(num);assert(side,label)not in seen;seen.add((side,label))
     if label=='Mlim':assert side=='i' and q>0;slope=q
     if label=='norm16/520':assert side=='i' and q>0;square=q
     if label.startswith('ge/'):
      j=label[3:];assert j.startswith('i:' if side=='i'else'e:')
      (rr if side=='i'else kk)[label]=sum((int(c)*R['atom'+str(h)]for h,c in geo[j].items()),0*o)
     if side=='i':assert q>0;acc+=q*rr[label]
     else:assert side=='e';acc+=q*kk[label]
    assert len(acc)==221 and acc==target-rhs*o
    rhs+=59553*slope
    calculated[name]=(rhs,slope,square)
    print(name,len(seen),'rows; rhs, tariff on M, retained square',rhs,slope,square,flush=True)
  assert [(ss,q) for ss,k,q in table['mass']['rows'] if k=='shadow']==[('i','24192/42139')]
  assert R['shadow']==D-b[8]
  mbase=2509468874
  assert calculated['angle']==(F(69038,18),F(1,18),0)
  assert calculated['mass']==(F(mbase,42139),0,F(738,42139))
  assert calculated['trade']==(mbase,0,738)
  for k,price,coef in [('G444',F(37423,2),1),('G226',74846,1),('G020',F(64891,2),1),('G222',154283,1),('G014',215719,1),('G228',F(21007,2),1),('G333',14544,1),('G121',90974,-1)]:
   v,sc,sq=calculated[k]
   assert price*sc==42139 and price*sq==738
   assert price*v==mbase+(2772*price if k=='G121' else 0)
  scarce={m:42139*m-mbase-738*(max(520,math.ceil(F(69038-m,18)))-520)**2 for m in range(59553,59557)}
  assert list(scarce.values())==[-1169,40970,83109,125248]
  for m,y in list(scarce.items())[1:]:
   feasible=[(u,v) for u in range(10)for v in range(11)if 48439*u+29088*v<=2*y]
   print('actual M',m,'allowed (335,333)',feasible,'max scarce:',max(680*u+1089*v for u,v in feasible))
  assert 14544*2<=40970 and 14544*2+F(48439,2)>40970 and 2*F(48439,2)>40970
  assert math.ceil(F(mbase+738*49,42139))==59554
  live=[(d,s) for d in range(527,531)for s in range(d%3,d+1,3)if 738*(d-520)**2+24192*s<=42139*59554-mbase]
  assert live==[(528,0)]
  assert 42139*59554-mbase-738*64==29900
  assert 29900//F(37423,2)==1 and 14544+F(48439,2)>29900
  assert 40970//F(37423,2)==2 and 40970//64891==0 and 40970//90974==0
  assert max(858-264+3*t+2*((264-3*t)//4) for t in range(12))==741
  print('PASS no-018 at rank 38 has M>=59554; joint exact scarce palette and 444 flag budget.')
if __name__=='__main__':main()
