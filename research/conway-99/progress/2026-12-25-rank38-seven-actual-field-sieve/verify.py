from pathlib import Path
from fractions import Fraction as F
import ast,base64,collections,gzip,hashlib,importlib.util,json,sys,tarfile,tempfile,contextlib,io,math
def read(p):return json.loads(gzip.decompress(base64.b64decode(p.read_text())))
def mod(f,name):
 sp=importlib.util.spec_from_file_location(name,f);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def refined(raw,V,gg):
 # Recompute exactly the original geometric row recipes on the certified reduced domain.
 with tempfile.TemporaryDirectory()as dn,tarfile.open(raw,'r:gz')as tar:
  root=Path(dn);(root/'shells.json.gz').write_bytes(tar.extractfile('./shells.json.gz').read());s=tar.extractfile('./geometry.py').read().decode().split("raw=json.load(gzip.open(root/'physical-rows.json.gz'))")[0]
  s=s.replace('Xys=fieldarcs()',"""pro={at:[]for at in V};Xys={}
for (at,x),z in kept.items():
 pro[at].append(x);Xys[at,x]={V[at][k]:sorted(us)for k,us in z.items()}""")
  s=s.replace('def twofan():','records={}\ndef twofan():').replace('    for l in ff1:',"    records[at,i,sec]=(sorted(sgs),[f[j]for j in pv],[recipes[j]for j in pv])\n    for l in ff1:")
  env={'__name__':'freshfan','__file__':str(root/'geometry.py'),'kept':gg}
  with contextlib.redirect_stdout(io.StringIO()):exec(s,env)
  return env['D'],env['records']
def main():
 p=Path(__file__).resolve().parent;at,base,raw,prior=map(Path,sys.argv[1:5])
 if len(sys.argv)>5:sys.path.insert(0,sys.argv[5])
 assert hashlib.sha256(prior.read_bytes()).hexdigest()=='b85fc50b6327561c0ad5ffc6d92615250a5aef25d892f15849d8f8afe0d781d2'
 old,cones,broad,records=mod(prior,'previous').physics(raw)
 with tarfile.open(raw,'r:gz')as t:V={tuple(a):v for a,v in json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['V']}
 prof=collections.defaultdict(lambda:collections.defaultdict(set))
 for (a,i,sec),(us,fs,rs) in records.items():
  if sec!='W':continue
  vi=V[a];n=len(vi);j=vi.index(i)
  for u in us:prof[a,tuple(u[k]+u[k+n]+(k==j)for k in range(n))][j].add(tuple(u[:n]))
 keep=mod(p/'domain.py','cells').gen(prof,V,*read(p/'domain.b64'))
 fresh,rc=refined(raw,V,keep)
 pr=read(p/'prices.b64');dgs=pr['prices'];flags=set(pr['fresh'])
 r=base.read_bytes();assert hashlib.sha1(b'blob '+str(len(r)).encode()+b'\0'+r).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
 m=mod(base,'cone38');m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
 R,K,(ar,D,n18,a,b,x,vs,L,o),_=m.cone(at,0,F(0));S=ar['C123']-99*o;E=693*R['atom770'];U=ar['C028']/2-6*S+E;J=ar['C222'];A=ar['C042']/2
 g=ar['G121'];T=L[26]-4*g;B=ar['G337'];H=L[20];ps=295218*R['atom912']-96*S+10*E;th=693*R['atom3803']
 r=693*R['atom486']-26*S+6*E+2*th+4*ps;R['rawedgebase']=A-5107*o-560*S+132*E-14*th-27*ps-1155*J-140*U+3*r
 R['s14']=S-E;R['positive20']=H-92*o;R['seven468']=g-468*o;R['twoFano']=4*o-ar['G014'];K['eqpsi']=ps-8316*R['atom3090']
 K.update(abs18=n18,absT=T,no24=L[24],no228=ar['G228'],no230=ar['G230'],od24=b[4],integerNativeHoff0=J)
 for tag,v in vs.items():
  if isinstance(tag[0],tuple)or tag[0]in('a','x','c','cx','obl'):K['abs18/'+str(tag)]=v
 def atoms(z):return sum((int(c)*R['atom'+str(j)]for j,c in z.items()if c),0*o)
 keys={k for val in dgs.values()for t,k,_ in val['rows']};assert flags<=keys
 for key in sorted(keys):
  if key.startswith(('fan/','densefan/')):
   t=key.split('/',1)[1];tab=fresh if key.startswith('dense')else (broad if key in flags else old)
   (K if t.startswith('e:')else R)[key]=atoms(tab[t])
  elif key.startswith('cone/'):R[key]=atoms(cones[key])
  elif key.startswith(('sighull/','densequad/')):
   rec=rc if key.startswith('dense')else records;tag,st=key.split('/',1)[1].split('=');qs=list(map(int,st.split(',')));at0,i,sec=ast.literal_eval(tag);phase='W'if sec=='E'else sec;us,fs,_=rec[at0,i,phase]
   assert len(qs)==len(fs)and fs[0]==(0,0,0)
   assert min(sum(q*(1 if ty==0 else u[k]if ty==1 else u[j]*(u[k]-(j==k)))for q,(ty,j,k)in zip(qs,fs))for u in us)>=0
   dr=collections.Counter()
   for shade,sg in ([('W',1),('C',-1)]if sec=='E'else[(sec,1)]):
    uu,ff,rr=rec[at0,i,shade];assert us==uu and fs==ff
    for q,ro in zip(qs,rr):
     for j,c in ro:
      if j>=0:dr[j]+=q*c*sg
   R[key]=atoms(dr)
 def chk(nm,V,fl,K):
  d=dgs[nm];q=F(d['value']);assert fl<q<fl+1;s=0*o;seen=set()
  for t,k,z in d['rows']:
   assert (t,k)not in seen;seen.add((t,k));w=F(z)
   if t=='i':assert w>0;s+=w*R[k]
   else:assert t=='e';s+=w*K[k]
  assert len(V)==221 and s==V-q*o
  print(nm,q,'lower integer',fl+1);return q
 chk('S',-S,-3,K);R['twoNative123']=R['atmost2S']=2*o-S
 chk('G222',-ar['G222'],-166,K);chk('Dmin',D,365,K);chk('Dmax',-D,-501,K)
 chk('B',B,96154,K);chk('U',-U,-471,K)
 U0=ar['G123']-99*o-7*ar['G014'];Ep=693*(344*R['atom769']-343*R['atom770'])
 for d in (0,1,2):
  gross=408240*o-(21+d)*(54*U0+10*Ep)-151*(54*S+10*E)+540*(2*H-11844*o)-30576*d*o
  q=chk('mid'+str(d),gross,(566508,540276,515205)[d],K|{'actualFano':ar['G014']-2*d*o})
  print('physical five-vertex flag weight, d=',d, 'at least',math.ceil(q*9/(14+56*(d>0))))
 assert set(dgs)=={'S','G222','Dmin','Dmax','B','U','mid0','mid1','mid2'}
 print('PASS 9 rational 221-coordinate witnesses and full physical support reduction.')
if __name__=='__main__':main()
