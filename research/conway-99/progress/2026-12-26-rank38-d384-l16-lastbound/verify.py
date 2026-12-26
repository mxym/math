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
 # Established surviving D384 inventory: L=16, C=375, I+Q0=0.
 K['LF']=ell-16*o;K['Cact']=C-375*o;K['ic']=I+Q0;eq.update(('LF','Cact','ic'))
 total=0*o
 for kind,allowed,tab in [('i',so,R),('e',eq,K)]:
  assert len(dict(cert[kind]))==len(cert[kind])
  for key,s in cert[kind]:
   w=F(s);assert key in allowed and (kind=='e' or w>0);total+=w*tab[key]
 z=F(cert['v']);assert z==-F(17779,386) and len(o)==221 and -U-total==z*o
 print('PASS: all 221 coordinates, U <=',-z,'< 47;',len(cert['i']),'positive +',len(cert['e']),'signed')
if __name__=='__main__':
 h=Path(sys.argv[5]);cert=json.loads((Path(__file__).resolve().parent/'certificate.json').read_text())
 stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes() for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),cert)
