from pathlib import Path
from fractions import Fraction as F
import ast,collections,base64,gzip,hashlib,importlib.util,json,sys,math,itertools,contextlib,io,tarfile,tempfile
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
  R.update(psicap=E-ps,thcap=S+E-2*ps);K['eqpsi']=ps-8316*R['atom3090']
  R.update(Psi=ps,edgeMax=10*U-r,edgeMin=r+2*E-2*ps,rawlin=10*U-r-10*(2*J-9*o))
  qq=A-5107*o-560*S+132*E-14*th-27*ps-1155*J;R['rawedgebase']=qq-140*U+3*r
  for k in range(47):
    sq=(2*k+1)*J-k*(k+1)*o;nv=F(5,18)*sq-F(3,2)*J
    R['8phy'+str(k)]=R['mat8'+str(k)]=U-nv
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
  K['no5cube']=b[5]
  for i,k in enumerate(finite()):R['nativeNo5/'+str(i)]=D/2+sum((b[j]*k[1+min(j%7,(-j)%7)]for j in b),0*o)+(1-k[3])*ar['C028']/2
  K['no8cube']=b[8];R['cap121']=1386*o+L[24]-g;kk0=K.copy();K['genuine026angle3']=b[3]
  # Same injected area, where no 121 also rules out nonunit raw 026.
  Kzero=K.copy();Kzero.update(abs26=L[26],abs121=g)
  for key,v in vs.items():
    if (key[0]=='a'and key[1]==5)or(key[0]=='t'and key[1]==3)or(isinstance(key[0],tuple)and 26 in key[0])or(key[0]=='obl'and 26 in key[1]):Kzero['abs26/'+str(key)]=v
  R['positive20']=H-92*o;R['121x24']=1386*o+L24-g
  R['esum']=(238392*R['atom478']-12*g)/2;R['tphysical']=T
  R['fprice']=R['123price']+F(30,7)*(ar['G123']-99*o)-30*ar['G014']
  R['jointF16']=6930*o-6*D-7*ar['G014']
  R['E0']=E;R['lc']=S;R['units']=U
  assert hashlib.sha256(tar.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
  p2=Path(sys.argv[5]);p3=Path(sys.argv[6])
  def loadmod(f,n,h):
    assert hashlib.sha256(f.read_bytes()).hexdigest()==h
    v=importlib.util.spec_from_file_location(n,f);q=importlib.util.module_from_spec(v);v.loader.exec_module(q);return q
  cells=loadmod(p2/'domain.py','cells','8e2aff6a9ed8438240b4ba4743fd32c416a1f18c8a5bb2e82bdd1a47ca602ae9')
  lcl=loadmod(p3/'localgraph.py','local','1283e3ae99efc5fda2f4a46bfaac40f106abcd59cffcc8712c09841aa802cf81')
  with tempfile.TemporaryDirectory()as td,tarfile.open(tar,'r:gz')as t:
    root=Path(td)
    for f in ['geometry.py','physical-rows.json.gz','certificates.json.gz','shells.json.gz']:(root/f).write_bytes(t.extractfile('./'+f).read())
    s=(root/'geometry.py').read_text()
    s=s.replace('def twofan():','recs={}\ndef twofan():').replace('    for l in ff1:',"    recs[at,i,sec]=(sorted(sgs),[f[j]for j in pv],[recipes[j]for j in pv])\n    for l in ff1:")
    assert s.count('miss={18,26}')==1
    gs={};rs={};fans={};cones={}
    for no121 in (False,True):
      ss=s if not no121 else s.split("raw=json.load(gzip.open(root/'physical-rows.json.gz'))")[0].replace('miss={18,26}','miss={18,26,121}')
      env={'__file__':str(root/'geometry.py'),'__name__':'fourthgeom'}
      with contextlib.redirect_stdout(io.StringIO()):exec(compile(ss,str(root/'geometry.py'),'exec'),env)
      V=env['V'];cells.V=V;gx={};fs0=env['recs'];rs[no121]=fs0;fans[no121]=env['D']
      for (a0,i,s0),(us,fs,rr)in fs0.items():
        if s0!='W':continue
        j=V[a0].index(i);n=len(V[a0])
        for u in us:
          xh=tuple(u[k]+u[n+k]+(k==j)for k in range(n));gx.setdefault((a0,xh),{}).setdefault(j,set()).add(tuple(u[:n]))
      assert len(gx)==len(env['Xys'])
      gs[no121]=gx
      if not no121:
        assert len(gx)==513
        for obj in env['obj']:
          for lbl,dr,_ in obj['i']:
            if lbl[0]=='cone':cones['cone/'+json.dumps(lbl[1],separators=(',',':'))]=dr
      else:print('extra no121 domain',len(gx),'whole histograms')
  def atoms(dr):return sum((int(c)*R['atom'+str(j)]for j,c in dr.items()if c),0*o)
  def read(f):return json.loads(gzip.decompress(base64.b64decode((p/f).read_bytes())))
  pr,targets=read('prices.b64');keys={k for d in pr.values()for t,k,w in d['rows']};jp=read('joint.b64')
  assert set(jp)=={k for k in keys if k.startswith(('allfourth/','no121whole/'))}
  for k in keys:
    if k.startswith('cone/'):R[k]=atoms(cones[k])
    if k.startswith('fan/'):
      sub=k[4:];v=atoms(fans[False][sub]);(K if sub.startswith('e:')else R)[k]=v
      if sub.startswith('e:'):Kzero[k]=v
    if k.startswith('no121fan/'):
      sub=k.split('/',1)[1];assert sub.startswith('e:');Kzero[k]=atoms(fans[True][sub])
    if k.startswith('sighull/'):
      tag,st=k.split('/',1)[1].split('=');qs=list(map(int,st.split(',')));a0,i,sec=ast.literal_eval(tag);src0='W'if sec=='E'else sec;us,fs,_=rs[False][a0,i,src0]
      assert len(qs)==len(fs)and fs[0]==(0,0,0)and min(sum(q*(1 if t==0 else u[l]if t==1 else u[j]*(u[l]-(j==l)))for q,(t,j,l)in zip(qs,fs))for u in us)>=0
      dr=collections.Counter()
      for ss,sg in ([('W',1),('C',-1)]if sec=='E'else[(sec,1)]):
        vv,ff,rr=rs[False][a0,i,ss];assert us==vv and fs==ff
        for q,rec in zip(qs,rr):
          for j,v in rec:
            if j>=0:dr[j]+=sg*q*v
      R[k]=atoms(dr)
  nh=0
  for k,(raw,(qs,corr,docs))in jp.items():
    no=k.startswith('no121whole/');data=rs[no];gd=gs[no];sh,sec=ast.literal_eval(k.split('/')[1]);assert sec in ('W','C','E')
    fs=[];ss0='W'if sec=='E'else sec;dr=collections.Counter()
    for j,i in enumerate(V[sh]):
      if (sh,i,ss0)not in data:continue
      us,ff,_=data[sh,i,ss0];p0=len(fs);fs.extend((j,f)for f in ff)
      for ss,sg in ([('W',1),('C',-1)]if sec=='E'else[(sec,1)]):
        v,ff1,rr=data[sh,i,ss];assert v==us and ff1==ff
        for h,rec in enumerate(rr):
          for atid,coef in rec:
            if atid>=0:dr[atid]+=sg*qs[p0+h]*coef
    assert len(qs)==len(fs)and type(corr)is int and all(type(v)is int for v in qs)
    assert {u:v for u,v in dr.items()if v}=={int(u):v for u,v in raw.items()}
    un=10000;ref=99*un;q0=[q-corr*(t==0)for q,(j,(t,v,l))in zip(qs,fs)];assert all(q%ref==0 for q in q0);q0=[q//ref for q in q0]
    dom={}
    for h,j,u,kind,*args in docs:
      assert j==-1 and u==[]and tuple(h)not in dom;dom[tuple(h)]=kind,args
    assert set(dom)=={h for a,h in gd if a==sh};nh+=len(dom)
    for h,(kind,args)in dom.items():
      ids,eq,iq=cells.matrix(sh,h,gd[sh,h]);iq+=lcl.matchrows(h,ids);cap=[h[w[0]]if len(w)==2 else 231 for w in ids];v=[0]*len(ids);rhs=0
      if kind=='empty':
        assert len(args)==1;rows=eq+iq;vis=set()
        for i,coef in args[0]:
          assert type(i)is int and 0<=i<len(rows)and i not in vis and type(coef)is int and coef and(i<len(eq)or coef<0);vis.add(i);rr,bb=rows[i];rhs+=coef*bb
          for j,cc in rr.items():v[j]+=coef*cc
        assert rhs>sum(max(0,x)*q for x,q in zip(v,cap));continue
      assert kind=='bounded'and len(args)==2
      for j,w in enumerate(ids):
        if len(w)!=2:continue
        k1,near=w;z=(*near,*(h[l]-near[l]-(l==k1)for l in range(len(h))))
        v[j]=un*sum(q*(1 if t==0 else z[l]if t==1 else z[i]*(z[l]-(i==l)))for q,(jj,(t,i,l))in zip(q0,fs)if k1==jj)
      for rows,du,isineq in [(eq,args[0],False),(iq,args[1],True)]:
        vis=set()
        for i,coef in du:
          assert type(i)is int and 0<=i<len(rows)and i not in vis and type(coef)is int and coef and(not isineq or coef<0);vis.add(i);rr,bb=rows[i];rhs+=coef*bb
          for j,cc in rr.items():v[j]-=coef*cc
      assert corr+rhs+sum(min(0,x)*q for x,q in zip(v,cap))>=0
    R[k]=atoms(raw)
  print('PASS physical whole-field prices',len(jp),'histogram receipts',nh)
  assert set(pr)==set(targets) and targets=={'all/Bmin': 76800, 'all/Bmax': -100734, 'all/Dmin': 66, 'all/Dmax': -582, 'all/R': 28789, 'zero/Bmin': 91121, 'zero/Bmax': -100104, 'zero/Dmin': 312, 'zero/Dmax': -460, 'zero/R': 41895}
  missing={k for n,d in pr.items() for t,k,w in d['rows'] if k not in (R if t=='i' else (Kzero if n.startswith('zero/') else K))};assert not missing,sorted(missing)
  valdict={'R':16*D+B-55440*o,'Bmin':B,'Bmax':-B,'Dmin':D,'Dmax':-D,'B5':B+5*g,'B6':B+6*g,'Jmax':-J,'Smax':-S}
  for nm,vc in targets.items():
    no=nm.startswith('zero/');kt=Kzero if no else K;ss=nm.split('/')[1];fl=vc;d=pr[nm];val=F(d['value']);assert fl<val<fl+1;v=0*o;seen=set()
    for t,k,w in d['rows']:
      assert(t,k)not in seen;seen.add((t,k));c=F(w)
      if t=='i':
        assert c>0 and(not k.startswith('no121whole/')or no);v+=c*R[k]
      else:assert t=='e';v+=c*kt[k]
    assert len(v)==221 and v==valdict[ss]-val*o
    print(nm,val,'=>',fl+1)
  print('PASS all',len(targets),'strict bounds on original 221 columns')
if __name__=='__main__':main()
