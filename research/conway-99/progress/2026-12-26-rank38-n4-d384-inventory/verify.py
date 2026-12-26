#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,sys
def stock(src,args,old,oldcert,cert):
 assert hashlib.sha256(src).hexdigest()=='b8d558157885cbe330a2bee27a038225ba89b2d723faf1cb927169b9b6660901'
 src=src.decode();key='    seen=set()';assert src.count(key)==1
 src=src.replace(key,'    return R,K,so,eq,rows,N,D,o,ar,E,J\n'+key)
 ns={'__name__':'nine_parent'};exec(compile(src,'pinned-parent','exec'),ns)
 R,K,so,eq,rows,N,D,o,ar,E,J=ns['verify'](*args,old,oldcert,[])
 for key in ('Ylo','upperIso','holes'):R[key]=rows[key];so.add(key)

 import base64,gzip
 assert hashlib.sha256(args[3]).hexdigest()=='8e60bf1c277ab47c3f7127010e742d264992c77bee981b5a5e684f2c90fcb19d'
 joint=json.loads(gzip.decompress(base64.b64decode(args[3])))
 chosen=["allfourth/((2, 28), 'W')/Bmin/3","allfourth/((0, 22), 'W')/Bmax/4","allfourth/((0, 22), 'W')/Bmax/6"]
 for name in chosen:
  terms=joint[name][0]
  assert terms and all(v==int(v) for v in terms.values())
  R[name]=sum((int(v)*R['atom'+str(i)] for i,v in terms.items()),0*o);so.add(name)
 eq.update(('Nfield','Dfield','Edata'))
 K.update(Nfield=N-4*o,Dfield=D-384*o,Edata=E)
 ell=ar['G014']/2;C=ar['C028']/2;U=ar['G123']-99*o-14*ell;g=ar['G121']
 I=98406*R['atom1023'];Q0=8316*R['atom3084']
 W=49896*R['atom1913']+16632*R['atom2837']
 R['physicalW']=W-264*N-20*J
 R['fourFields']=4*(390861061*o-1000000*D-874992*ell)+2000000*o+744792*(U-N)
 so.update(('physicalW','fourFields'))
 def ceil(x):return -((-x.numerator)//x.denominator)
 def floor(x):return x.numerator//x.denominator
 seen=set()
 def check(tag,obj,l=None,c=None,iq=None,gg=None,pay=None):
  good=set(so);eqs=set(eq)
  for key,row,n in [('LF',ell,l),('Cact',C,c),('ic',I+Q0,iq),('gval',g,gg)]:
   if n is not None:K[key]=row-n*o;eqs.add(key)
  if pay is not None:
   assert l is not None
   m=lambda di:max(0,ceil(F(1000000*di+874992*l-390861061,744792)))
   assert pay==3*m(384)+m(382)
   R['paid']=U-N-pay*o;good.add('paid')
  pf=cert[tag];seen.add(tag);total=0*o
  for kind,allowed,tab in [('i',good,R),('e',eqs,K)]:
   assert len(dict(pf[kind]))==len(pf[kind])
   for key,s in pf[kind]:
    v=F(s);assert key in allowed and (kind=='e' or v>0);total+=v*tab[key]
  z=F(pf['v']);assert len(o)==221 and obj-total==z*o
  print('PASS',tag,z,len(pf['i']),len(pf['e']));return z
 assert ceil(check('rootL0',ell))==14 and floor(-check('rootL1',-ell))==18
 assert floor(-check('L14u',-U,14))<4+29
 assert ceil(check('L18c0',C,18))>floor(-check('L18c1',-C,18))
 for l,pm in ((15,33),(16,37),(17,42)):
  cc=359+l;assert ceil(check(str(l)+'loC',C,l,pay=pm))==cc==floor(-check(str(l)+'hiC',-C,l,pay=pm))
  assert floor(-check(str(l)+'I',-I-Q0,l,cc,pay=pm))==0
 assert check('L15minI',I+Q0,15,374,pay=33)>0
 assert ceil(check('16g',g/2,16,375,0,pay=37))==1385
 ok=dict(l=16,c=375,iq=0,gg=2770,pay=37);raw20=ar['G020']/2
 assert ceil(check('L16minG20hf',raw20,**ok))>floor(-check('L16maxG20hf',-raw20,**ok))
 assert ceil(check('L17minG',g/2,17,376,0,pay=42))==1386
 ok=dict(l=17,c=376,iq=0,gg=2772,pay=42)
 assert floor(-check('L17maxU',-U,**ok))==46 and floor(-check('L17maxJ',-J,**ok))==0
 assert seen==set(cert)
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5]);cert={}
 for p in sorted(Path(__file__).resolve().parent.glob('certificates-*.json')):cert.update(json.loads(p.read_text()))
 stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),cert)
