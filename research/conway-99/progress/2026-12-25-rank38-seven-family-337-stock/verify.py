"""Exact physical colored-neighborhood certificates; no optimization software."""
import ast,base64,collections,contextlib,gzip,hashlib,importlib.util,io,json,math,sys,tarfile,tempfile
from pathlib import Path
from fractions import Fraction as F
def physics(src):
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tempfile.TemporaryDirectory() as dn,tarfile.open(src,'r:gz') as t:
  d=Path(dn)
  for x in ['geometry.py','physical-rows.json.gz','certificates.json.gz','shells.json.gz']:
   (d/x).write_bytes(t.extractfile('./'+x).read())
  original=(d/'geometry.py').read_text()
  def run(s):
   env={'__file__':str(d/'geometry.py'),'__name__':'geometry_cold'}
   with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(d/'geometry.py'),'exec'),env)
   return env
  root=run(original)
  assert sum(map(len,root['pro'].values()))==513
  parent=root['raw'];cone={}
  for obj in root['obj']:
   for lbl,rr,coeff in obj['i']:
    if lbl[0]=='cone':cone['cone/'+json.dumps(lbl[1],separators=(',',':'))]=rr
  assert original.count('miss={18,26}')==1
  s=original.replace('miss={18,26}','miss={18,26,24,228,230}')
  s=s.split("raw=json.load(gzip.open(root/'physical-rows.json.gz'))")[0]
  assert s.count('def twofan():')==1 and s.count('    for l in ff1:')==1
  s=s.replace('def twofan():','records={}\ndef twofan():').replace('    for l in ff1:',"    records[at,i,sec]=(sorted(sgs),[f[j] for j in pv],[recipes[j] for j in pv])\n    for l in ff1:")
  face=run(s)
  assert sum(map(len,face['pro'].values()))==466 and len(face['records'])==311 and sum(len(x[0])for x in face['records'].values())==35174
  return parent,cone,face['D'],face['records']
def main():
 p=Path(__file__).resolve().parent
 at,base,geometry=map(Path,sys.argv[1:4])
 if len(sys.argv)>4:sys.path.insert(0,sys.argv[4]) # optional offline python-flint
 raw=base.read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
 obj=json.loads(gzip.decompress(base64.b64decode((p/'receipts.b64').read_text())))
 old,cones,geom,records=physics(geometry)
 sp=importlib.util.spec_from_file_location('base38',base);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
 m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
 R,K,(ar,D,n18,a,b,x,vs,L,o),_=m.cone(at,0,F(0))
 S=ar['C123']-99*o;E=693*R['atom770'];U=ar['C028']/2-6*S+E;J=ar['C222'];A=ar['C042']/2
 g=ar['G121'];T=L[26]-4*g;B=ar['G337'];H=L[20]
 ps=295218*R['atom912']-96*S+10*E;th=693*R['atom3803']
 r=693*R['atom486']-26*S+6*E+2*th+4*ps
 R['rawedgebase']=A-5107*o-560*S+132*E-14*th-27*ps-1155*J-140*U+3*r
 R['seven468']=g-468*o
 K.update(abs18=n18,absT=T,no24=L[24],no228=ar['G228'],no230=ar['G230'],od24=b[4])
 for tag,v in vs.items():
  if isinstance(tag[0],tuple)or tag[0]in('a','x','c','cx','obl'):K['abs18/'+str(tag)]=v
 def atoms(z):return sum((int(c)*R['atom'+str(j)]for j,c in z.items()if c),0*o)
 keys={k for val in obj['prices'].values()for t,k,_ in val['rows']}
 assert set(obj['fresh'])<=keys
 usedc=0
 for key in sorted(keys):
  if key.startswith('fan/'):
   tag=key[4:];table=geom if key in obj['fresh'] else old
   (K if tag.startswith('e:')else R)[key]=atoms(table[tag])
  elif key.startswith('cone/'):R[key]=atoms(cones[key])
  elif key.startswith('sighull/'):
   tag,qs=key[8:].split('=');at0,i,sec=ast.literal_eval(tag);qs=list(map(int,qs.split(',')))
   phase='W' if sec=='E'else sec;us,fs,rs=records[at0,i,phase]
   assert len(qs)==len(fs) and fs[0]==(0,0,0)
   assert min(sum(q*(1 if ty==0 else u[k]if ty==1 else u[j]*(u[k]-(j==k))) for q,(ty,j,k)in zip(qs,fs))for u in us)>=0
   dr=collections.Counter()
   for shade,s in ([('W',1),('C',-1)]if sec=='E'else[(sec,1)]):
    uu,ff,rec=records[at0,i,shade];assert uu==us and ff==fs
    for q,row in zip(qs,rec):
     for j,cc in row:
      if j>=0:dr[j]+=s*q*cc
   R[key]=atoms(dr);usedc+=1
 targets={'Bmin':(B,96151),'Bmax':(-B,-98904),'Jmax':(-J,-1),'Umax':(-U,-475),'Hmin':(H,6166),'Hmax':(-H,-6360),'gmax':(-g,-718)}
 assert set(obj['prices'])==set(targets)
 for nm,(v,k) in targets.items():
  price=obj['prices'][nm];s=F(price['value']);assert k<s<k+1;acc=0*o;seen=set()
  for t,key,w in price['rows']:
   assert (t,key)not in seen;seen.add((t,key));q=F(w)
   if t=='e':acc+=q*K[key]
   else:assert t=='i'and q>0;acc+=q*R[key]
  assert len(v)==221 and v-s*o==acc
  print(nm, s, 'integer lower bound',k+1)
 assert usedc==28 and (96152+4157)//4158==24 and 98903-96152==2751 and 717//2*2==716
 print('PASS: 466 profiles, 35174 pointed signatures; 28 new quadratic inequalities and 7 original-coordinate exact prices.')
if __name__=='__main__':main()
