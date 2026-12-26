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
 # Earlier N4,D384 package: L=17, C=376, I+Q0=0, g=2772, U=46, J=0.
 K.update(LF=ell-17*o,Cact=C-376*o,ic=I+Q0,gval=g-2772*o,Jf=J,nU=U-46*o)
 eq.update(('LF','Cact','ic','gval','Jf','nU'))
 R['paid']=U-N-42*o;so.add('paid')
 H=ar['G222']-2*ell
 def check(tag,obj):
  pf=cert[tag];total=0*o
  for kind,allowed,tab in [('i',so,R),('e',eq,K)]:
   assert len(dict(pf[kind]))==len(pf[kind])
   for key,s in pf[kind]:
    v=F(s);assert key in allowed and (kind=='e' or v>0);total+=v*tab[key]
  z=F(pf['v']);assert len(o)==221 and obj-total==z*o;print('PASS',tag,z,len(pf['i']),len(pf['e']));return z
 assert 0<=-check('17maxH',-H)<1
 K['Hval']=H;eq.add('Hval')
 for k,r,v in [('r20',ar['G020']/2,2572),('r333',ar['G333'],15),('wp',693*R['atom486'],96),('g226',ar['G226'],8930)]:
  lo=check('17min'+k,r);hi=-check('17max'+k,-r);assert ceil(lo)==v==floor(hi)
  K[k]=r-v*o;eq.add(k)
 c42=ar['C042']/2
 assert check('17minC42',c42)==-check('17maxC42',-c42)==F(2777653,49)
 assert F(2777653,49).denominator!=1 and len(cert)==11
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5]);cert={}
 for p in sorted(Path(__file__).resolve().parent.glob('certificates-*.json')):cert.update(json.loads(p.read_text()))
 stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),cert)
