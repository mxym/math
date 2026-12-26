"""N=4, D=387, L=4: fifteen exact 221-coordinate shelves and two small integer cuts."""
from pathlib import Path
import json,hashlib,base64,gzip,sys
from fractions import Fraction as F
def import_pinned(fn,sha,name):
 data=fn.read_bytes();assert hashlib.sha256(data).hexdigest()==sha;ns={'__name__':name};exec(compile(data,name,'exec'),ns);return ns
def run(paths,encoded):
 p,h,d,b,s,wsrc,nsrc=paths
 six=(s/'verify.py').read_bytes();assert hashlib.sha256(six).hexdigest()=='e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3'
 needle=' cd=lambda n,d:';ts=six.decode();assert ts.count(needle)==1
 ts=ts.replace(needle,' return R,K,so,eq,N,D,o,ar,E,J,ell,C,U,g,I,Q0\n'+needle);ns={'__name__':'six_shelf'};exec(compile(ts,'pinned-six-shelf','exec'),ns)
 R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q0=ns['stock']((b/'verify.py').read_bytes(),[(p/k).read_bytes()for k in ('source.zip','base.py','replay.tar.gz')]+[(h/'joint.b64').read_bytes()],(d/'verify_prices.py').read_bytes(),(d/'certificates.json').read_bytes(),{})
 K.update(Dfield=D-387*o,LF=L-4*o,Nfield=N-4*o,Edata=E,saturated=g-2772*o);eq.update(('LF','saturated'))
 R['truepay']=U-N;so.add('truepay')
 # Both sets of genuine stationary triple identities are recomputed from the original 4066 raw atoms.
 sw=import_pinned(wsrc/'verify.py','d2f2cd38014959a6522aa04a6cad8e98681c271c0ad08023b9382c5f4fddadfe','ordinary-79')
 sn=import_pinned(nsrc/'verify.py','19418cce526cef772b4fff5d4435a0c002d6a85f06c2e80da62c09fbc6f397c0','native-56')
 meta=sw['load_meta'](p/'replay.tar.gz');tw,cw=sw['whole_three'](meta);tn,cn=sn['native_three'](meta);assert (len(tw),len(tn))==(79,56)
 ids={(t[0],t[1],tuple(t[2])):i for i,t in enumerate(meta['raw'])if isinstance(t,list)}
 def ordinary(i):
  shp,_,lab=meta['raw'][i];c=ids.get((shp,'C',tuple(lab)));return 344*R['atom'+str(i)]-(343*R['atom'+str(c)] if c is not None else 0*o)
 Kall=693*(344*R['atom769']-343*R['atom770']); assert cw[3,(-1,-1,1)][0]==3710 and cn[3,(-1,-1,1)][0]==3711
 Jall=693*ordinary(3710);Jn=693*R['atom3711']
 for i,(n,k,j,l,st) in tw.items():
  nm='Zord'+str(i);K[nm]=ordinary(i)-n*U-k*Kall-j*Jall-l*L-st*o;eq.add(nm)
 # In the native model E=0, so writing a term kE changes no physical equation.
 # Retain the explicit transposed k from its ordinary row for exact all-column replay.
 for i,(n,j,st) in tn.items():
  sh,_,lb=meta['raw'][i];ii=ids[sh,'W',tuple(lb)];a,k,c,l,z=tw[ii];assert (a,c,z)==(n,j,st)
  nm='nativeZ'+str(i);K[nm]=R['atom'+str(i)]-n*N-k*E-j*Jn-st*o;eq.add(nm)
 cert={k:json.loads(gzip.decompress(base64.b64decode(v)))for k,v in encoded.items()};seen=set()
 def ck(tag,obj):
  q=cert[tag];assert tag not in seen;seen.add(tag);res=0*o
  for typ,tab,allow in [('i',R,so),('e',K,eq)]:
   assert len(dict(q[typ]))==len(q[typ])
   for nm,coef in q[typ]:
    a=F(coef);assert nm in allow and(typ=='e' or a>0),(tag,nm);res+=a*tab[nm]
  f=F(q['v']);assert len(obj)==221 and obj-res==f*o;print('PASS',tag,f,len(q['i']),len(q['e']));return f
 K['ALLU']=U-4*o;K['rawC']=C-360*o;eq.update(('ALLU','rawC'))
 assert 1<ck('360Ilow',I)<=-ck('360Iup',-I)<2
 eq.remove('ALLU');K['rawC']=C-359*o;h0=ar['G222']-2*L
 for k,row in [('h',h0),('I',I),('Q',Q0)]:assert -1<ck('359'+k,-row)<=0
 K.update(noH=h0,noI=I,noQ=Q0);eq.update(('noH','noI','noQ','ALLU'))
 vs=[ar['G226'],F(1,2)*ar['G020'],ar['G333'],ar['G228']]
 for u in (4,5,6):
  K['ALLU']=U-u*o;cc=21+14*4+36*387+35*2772+35*u
  def t(i):
   a=[(i*j+24)%49-24 for j in (1,-17,-41,-26)]
   return F(1,49)*(sum((c*v for c,v in zip(a,vs)),0*o)-(i*cc%49)*o)
  t1=t(1);lo=ck('u%dt1l'%u,t1);hi=-ck('u%dt1u'%u,-t1)
  if u==6:
   assert -703<lo<=hi<-702;continue
  assert -704<lo<=-703<=hi<-702;K['CGt1']=t1+703*o;eq.add('CGt1')
  if u==4:
   assert -271<ck('u4t4l',t(4))<=-ck('u4t4u',-t(4))<-270
  else:
   e=vs[1]-vs[3];assert 2541<ck('u5el',e)<=-ck('u5eu',-e)<2542
  eq.remove('CGt1')
 assert set(cert)==seen and len(seen)==15
 print('PASS entire no125 fourth N4 D387 L4, both supports, all four prior (U,g,C) states excluded')
if __name__=='__main__':
 run(list(map(Path,sys.argv[1:])),json.loads(Path(__file__).with_name('certificates.b64.json').read_text()))
