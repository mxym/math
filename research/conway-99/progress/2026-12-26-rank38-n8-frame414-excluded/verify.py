#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,sys
def stock(src,args,old,oldcert,cert):
 assert hashlib.sha256(src).hexdigest()=='b8d558157885cbe330a2bee27a038225ba89b2d723faf1cb927169b9b6660901'
 src=src.decode();key='    seen=set()';assert src.count(key)==1
 src=src.replace(key,'    return R,K,so,eq,rows,N,D,o,ar,E\n'+key)
 ns={'__name__':'nine_parent'};exec(compile(src,'pinned-parent','exec'),ns)
 R,K,so,eq,rows,N,D,o,ar,E=ns['verify'](*args,old,oldcert,[])
 for key in ('Ylo','upperIso','holes'):R[key]=rows[key];so.add(key)
 K.update(Nfield=N-8*o,Dfield=D-414*o,Enone=E);eq.update(('Nfield','Dfield','Enone'));total=o*0
 for kind,names,d in [('i',so,R),('e',eq,K)]:
  assert len(dict(cert[kind]))==len(cert[kind])
  for key,x in cert[kind]:
   w=F(x);assert key in names and (kind=='e' or w>0)
   total+=w*d[key]
 v=F(cert['v']);assert v==F(-2073587,91) and -ar['G024']/2-total==v*o and len(o)==221
 em={k:F(x)for k,x in cert['e']};assert [em[k]for k in ['Dfield','Nfield','Enone']]==[F(1804,91),-F(7255,182),F(238,13)]
 print('PASS original 221: rows',len(cert['i']),len(cert['e']),'upper native-neutral raw shelf (G024 / 2):',-v)
 for d in [412,413,414]:
  u=-v-em['Dfield']*(d-414);gap=448*d+F(60,43)*d*d+32*u-F(16*d)**2/38
  print('D',d,'L24 maximum',u,'Frobenius variance limit',gap)
  assert (gap<0)==(d==414)
if __name__=='__main__':
 if len(sys.argv)>1:
  h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificate.json').read_text()))