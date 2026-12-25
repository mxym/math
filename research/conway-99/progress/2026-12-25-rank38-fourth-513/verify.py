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
  K.update(abs18=n18,absT=T)
  for t,v in vs.items():
    if isinstance(t[0],tuple)or t[0]in('a','x','c','cx','obl'):K['abs18/'+str(t)]=v
  assert hashlib.sha256(tar.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
  with tempfile.TemporaryDirectory()as td,tarfile.open(tar,'r:gz')as t:
    root=Path(td)
    for f in ['geometry.py','physical-rows.json.gz','certificates.json.gz','shells.json.gz']:(root/f).write_bytes(t.extractfile('./'+f).read())
    script=(root/'geometry.py').read_text();assert 'miss={18,26}'in script
    env={'__file__':str(root/'geometry.py'),'__name__':'whole_fourth'}
    with contextlib.redirect_stdout(io.StringIO()):exec(compile(script,str(root/'geometry.py'),'exec'),env)
    assert len(env['Xys'])==sum(map(len,env['pro'].values()))==513
  inds=env['raw'];cones={}
  for obj in env['obj']:
    for lbl,dr,_ in obj['i']:
      if lbl[0]=='cone':cones['cone/'+json.dumps(lbl[1],separators=(',',':'))]=dr
  def atoms(dr):return sum((int(c)*R['atom'+str(j)]for j,c in dr.items()if c),0*o)
  pr=json.loads(gzip.decompress(base64.b64decode((p/'prices.b64').read_text())))
  keys={k for d in pr.values()for t,k,w in d['rows']};new=0
  for k in keys:
    if k.startswith('cone/'):R[k]=atoms(cones[k]);new+=1
    if k.startswith('fan/'):
      sub=k[4:];(K if sub.startswith('e:')else R)[k]=atoms(inds[sub]);new+=1
  costs={'Bmin':(B,74314),'Bmax':(-B,-101997),'B5':(B+5*g,88174),'B6':(B+6*g,89492),'Jmax':(-J,-6),'Smax':(-S,-55),'Dmin':(D,61),'Dmax':(-D,-668),'Hmax':(-H,-6533)}
  assert set(pr)==set(costs)
  for nm,(target,fl)in costs.items():
    dg=pr[nm];v=F(dg['value']);assert fl<v<fl+1;ac=0*o;seen=set()
    for typ,k,w in dg['rows']:
      assert (typ,k)not in seen;seen.add((typ,k));z=F(w)
      if typ=='i':assert z>0;ac+=z*R[k]
      else:assert typ=='e';ac+=z*K[k]
    assert len(ac)==len(target)==221 and ac==target-v*o
    print(nm,v,'=>',fl+1)
  print('PASS 513 entire-entry histograms,',new,'physical geometry rows and',len(costs),'strict 221-coordinate certificates.')
if __name__=='__main__':main()
