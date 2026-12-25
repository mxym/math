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
 p0=Path(sys.argv[8]);p=Path(__file__).resolve().parent
 assert hashlib.sha256((p0/'fargraph.py').read_bytes()).hexdigest()=='43b2f6145c6f3ccf319f83a7be9d1c3b71498151b610fcdc402a618f187c38e3'
 assert hashlib.sha256((p0/'far.b64').read_bytes()).hexdigest()=='e52129fdda719f00ca56afadd966dc7749f9ec42becf6bb080c3c9698ee93386'
 src0=read(p/'proofs.b64');trees=src0['trees'];eks=src0['eqs']
 at,base,raw,prior=map(Path,sys.argv[1:5])
 pp=Path(sys.argv[5])
 if len(sys.argv)>6:sys.path.insert(0,sys.argv[6])
 assert hashlib.sha256((pp/'domain.py').read_bytes()).hexdigest()=='8e2aff6a9ed8438240b4ba4743fd32c416a1f18c8a5bb2e82bdd1a47ca602ae9'
 assert hashlib.sha256((pp/'domain.b64').read_bytes()).hexdigest()=='6ac4f44b8934b7bfe94d9e8f1baadb3114d0e8c023116f45685f236fbf8ce5d7'
 assert hashlib.sha256(prior.read_bytes()).hexdigest()=='b85fc50b6327561c0ad5ffc6d92615250a5aef25d892f15849d8f8afe0d781d2'
 old,cones,broad,records=mod(prior,'previous').physics(raw)
 with tarfile.open(raw,'r:gz')as t:V={tuple(a):v for a,v in json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['V']}
 prof=collections.defaultdict(lambda:collections.defaultdict(set))
 for (a,i,sec),(us,fs,rs) in records.items():
  if sec!='W':continue
  vi=V[a];n=len(vi);j=vi.index(i)
  for u in us:prof[a,tuple(u[k]+u[k+n]+(k==j)for k in range(n))][j].add(tuple(u[:n]))
 cells=mod(pp/'domain.py','cells');keep=cells.gen(prof,V,*read(pp/'domain.b64'))
 p2=Path(sys.argv[7]);assert hashlib.sha256((p2/'localgraph.py').read_bytes()).hexdigest()=='1283e3ae99efc5fda2f4a46bfaac40f106abcd59cffcc8712c09841aa802cf81'
 assert hashlib.sha256((p2/'domains.b64').read_bytes()).hexdigest()=='3eefd35237032319e318bcc2858a8af0e72dd235cf9987928938e2c81c827478'
 local=mod(p2/'localgraph.py','localgraph');sphgeo,fg=local.restrict(cells,V,keep,read(p2/'domains.b64'))
 fargraph=mod(p0/'fargraph.py','fargraph');fargraph.deep=local.deep
 fresh,rc=refined(raw,V,keep);sf,srec=refined(raw,V,sphgeo)
 pr=read(p0/'prices.b64');dgs=pr['prices'];flags=set(src0['fresh'])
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
 keys={k for val in dgs.values()for t,k,_ in val['rows']};keys.update(set(eks[0])|set(eks[1]));keys.update(k for ts in trees.values()for rec in ts.values()for k,w in rec.get('proof',{}).get('a',[])if isinstance(k,str));assert flags<=keys
 for key in sorted(keys):
  if key.startswith(('fan/','densefan/','spherefan/')):
   t=key.split('/',1)[1];tab=sf if key.startswith('sphere')else(fresh if key.startswith('dense')else (broad if key in flags else old))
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
 jp=read(p/'joint.b64'); assert set(jp)=={k for k in keys if k.startswith(('physicalpoly/','physicalmatch/','sphereprice/'))}
 num=0
 for k,(raw0,(qs,corr,docs)) in jp.items():
  ruse,guse=(srec,sphgeo)if k.startswith('sphereprice/')else(rc,keep);a0,ss=ast.literal_eval(k.split('/')[1]);assert ss in ('C','W','E')
  fs=[];dr=collections.Counter();sources=[('W',1),('C',-1)]if ss=='E'else[(ss,1)]
  for j,i in enumerate(V[a0]):
   src=sources[0][0]
   if (a0,i,src)not in ruse:continue
   ix=len(fs);us,ff,_=ruse[a0,i,src];assert ff[0]==(0,0,0)
   fs.extend((j,f)for f in ff)
   for se,sg in sources:
    u2,f2,rr=ruse[a0,i,se];assert us==u2 and ff==f2 and len(rr)==len(f2)
    for h,rec in enumerate(rr):
     for atom,c in rec:
      if atom>=0:dr[atom]+=qs[ix+h]*sg*c
  assert len(fs)==len(qs)and all(type(z)is int for z in qs)and type(corr)is int
  assert {z:c for z,c in dr.items()if c}=={int(z):c for z,c in raw0.items()}
  dx={tuple(x):(eq,iq)for x,eq,iq in docs};assert len(dx)==len(docs)and set(dx)=={x for a,x in guse if a==a0}
  for x,(xe,xi)in dx.items():
   ids,eq,iq=cells.matrix(a0,x,guse[a0,x]);aa=[0]*len(ids);b0=0
   if k.startswith(('physicalmatch/','sphereprice/')):iq=iq+local.matchrows(x,ids)
   for h,w in enumerate(ids):
    if len(w)!=2:continue
    j,near=w;u=(*near,*(x[v]-near[v]-(v==j)for v in range(len(x))))
    aa[h]=1000*sum((q-corr*(t==0))*(1 if t==0 else u[l]if t==1 else u[v]*(u[l]-(v==l)))for (jj,(t,v,l)),q in zip(fs,qs)if jj==j)
   for terms,rows,sign in ((xe,eq,0),(xi,iq,-1)):
    seen=set()
    for ii,mul in terms:
     assert type(mul)is int and mul and (not sign or mul<0)and type(ii)is int and 0<=ii<len(rows)and ii not in seen;seen.add(ii)
     row,bb=rows[ii];b0+=mul*bb
     for h,c in row.items():aa[h]-=mul*c
   assert 99000*corr+b0+sum(min(0,v)*(x[w[0]]if len(w)==2 else 231)for v,w in zip(aa,ids))>=0
  R[k]=atoms(raw0);num+=len(dx)
 print('PASS',len(jp),'joint whole-field prices on',num,'signed histogram receipts')
 fp=read(p0/'far.b64');assert set(fp)=={k for k in keys if k.startswith('farv2-')}
 nt=ne=0
 for k,(raw0,(qs,corr,docs)) in fp.items():
  a0,ss=ast.literal_eval(k.split('/')[1]);assert ss in ('W','C','E');fs=[];dr=collections.Counter()
  sources=[('W',1),('C',-1)]if ss=='E'else[(ss,1)]
  for j,i in enumerate(V[a0]):
   if (a0,i,sources[0][0])not in srec:continue
   us,ff,_=srec[a0,i,sources[0][0]];assert ff[0]==(0,0,0);ix=len(fs);fs.extend((j,f)for f in ff)
   for se,sg in sources:
    u2,f2,rr=srec[a0,i,se];assert us==u2 and ff==f2 and len(rr)==len(f2)
    for h,rec in enumerate(rr):
     for atom,c in rec:
      if atom>=0:dr[atom]+=qs[ix+h]*sg*c
  assert len(fs)==len(qs)and type(corr)is int and all(type(v)is int for v in qs)
  assert {z:c for z,c in dr.items()if c}=={int(z):c for z,c in raw0.items()}
  un=10000;ref=99*un;q0=[q-corr*(t==0)for q,(j,(t,v,l))in zip(qs,fs)];assert all(z%ref==0 for z in q0);q0=[z//ref for z in q0]
  dx={(tuple(x),i,tuple(u)):(kind,d)for x,i,u,kind,*d in docs};assert len(dx)==len(docs)
  expected=set()
  for (ax,x),gg in fg.items():
   if ax!=a0:continue
   j=min((h for h,nh in enumerate(x)if nh),key=lambda h:(len(gg[h]),x[h],h))
   expected.update((x,j,u)for u in gg[j])
  assert set(dx)==expected
  for (x,j,u),(kind,rr)in dx.items():
   mother=cells.matrix(a0,x,fg[a0,x]);ids=mother[0];eq,iq,cap=fargraph.sr(x,fg[a0,x],j,u,mother);aa=[0]*len(cap);rhs=0;nt+=1
   if kind=='empty':
    assert len(rr)==1;Rloc=eq+iq;seen=set()
    for ii,mul in rr[0]:
     assert type(ii)is int and 0<=ii<len(Rloc)and ii not in seen and type(mul)is int and mul and (ii<len(eq)or mul<0);seen.add(ii)
     r,bb=Rloc[ii];rhs+=mul*bb
     for h,c in r.items():aa[h]+=mul*c
    assert rhs>sum(max(0,v)*c for v,c in zip(aa,cap));ne+=1;continue
   assert kind=='bounded'and len(rr)==2
   for h,idw in enumerate(ids):
    if len(idw)!=2:continue
    j0,nu=idw;vv=(*nu,*(x[g]-nu[g]-(g==j0)for g in range(len(x))))
    aa[h]=un*sum(q*(1 if t==0 else vv[l]if t==1 else vv[v]*(vv[l]-(v==l)))for (c,(t,v,l)),q in zip(fs,q0)if c==j0)
   for terms,rows,sign in ((rr[0],eq,0),(rr[1],iq,-1)):
    seen=set()
    for ii,mul in terms:
     assert type(mul)is int and mul and (not sign or mul<0)and type(ii)is int and 0<=ii<len(rows)and ii not in seen;seen.add(ii)
     row,bb=rows[ii];rhs+=mul*bb
     for h,c in row.items():aa[h]-=mul*c
   assert corr+rhs+sum(min(0,v)*c for v,c in zip(aa,cap))>=0
  R[k]=atoms(raw0)
 print('PASS',len(fp),'far-triangle whole-field prices;',nt,'complete rooted alternatives;',ne,'strictly empty')
 def chk(nm,V,fl,K):
  d=dgs[nm];q=F(d['value']);assert fl<q<fl+1;s=0*o;seen=set()
  for t,k,z in d['rows']:
   assert (t,k)not in seen;seen.add((t,k));w=F(z)
   if t=='i':assert w>0;s+=w*R[k]
   else:assert t=='e';s+=w*K[k]
  assert len(V)==221 and s==V-q*o
  print(nm,q,'lower integer',fl+1);return q
 R['twoNative123']=R['atmost2S']=2*o-S
 R['atmostOne123']=o-S;K['zeroPos123']=E
 assert len(dgs)==1
 chk('0Bmin',B,96382,K|{'numNative123':S})
 print('PASS exact seven-palette lower bound: actual G337 >= 96383 (S=0; prior S=1 >=96968).')
 from flint import fmpq as Q, fmpq_mat as M
 def qq(v):return Q(v.numerator,v.denominator)
 def ff(v):return F(int(v.numerator),int(v.denominator))
 stocks={'G014':ar['G014']/2,'G016':D,'G020':H,'G121':g/2,'L022':L[22],'unit028':U,'G222':ar['G222'],'G226':ar['G226'],'C339':ar['C339'],'BB':B}
 tot=0
 for name,ts in sorted(trees.items()):
  tag,cc,ss,targ=name[:-8].split('_');cc,ss,targ=int(cc),int(ss),int(targ);assert tag=='itree' and cc in (0,1) and ss in (-1,1) and targ>0
  # The atlas contains 221 original coordinates, with the last one the constant.
  ks=K|{'numNative123':S-cc*o};KK=M([[qq(v)for v in ks[k]]for k in eks[cc]]);red,rk=KK.rref();assert rk==len(eks[cc])==164 and KK.ncols()==221
  piv=[next(j for j in range(221)if red[h,j])for h in range(rk)]
  used=set();leaves=[]
  def walk(key,guards):
   assert key not in used;used.add(key);obj=ts[key]
   if 'cut'in obj:
    assert set(obj)=={'cut'};k,f=obj['cut'];assert k in stocks and k!='BB'and type(f)is int
    walk(key+'0',guards+[f*o-stocks[k]]);walk(key+'1',guards+[stocks[k]-(f+1)*o]);return
   assert set(obj)=={'proof'}
   prs=obj['proof'];val=F(prs['value']);assert val>0
   # All guards and atlas inequalities are >=0. A zero modulo the physical
   # equalities after adding positive val is the strict contradiction.
   gg=guards+[ss*(targ*o-B)];seen=set();v=val*o
   for k,coef in prs['a']:
    w=F(coef);assert w>0 and k not in seen;seen.add(k)
    if type(k)is str:v+=w*R[k]
    else:assert type(k)is int and 0<=k<len(gg);v+=w*gg[k]
   leaves.append(v)
  walk('r',[]);assert used==set(ts)
  LL=M([[qq(v)for v in row]for row in leaves]);co=M([[LL[i,j]for j in piv]for i in range(LL.nrows())])
  assert LL==co*red
  print('PASS',name,'complete tree',len(ts),'nodes',len(leaves),'strict leaves');tot+=len(leaves)
 print('PASS all',tot,'integer-exclusion leaves on the original 221-coordinate atlas.')
if __name__=='__main__':main()
