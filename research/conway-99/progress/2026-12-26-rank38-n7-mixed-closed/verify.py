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
 K.update(Nfield=N-7*o,Dfield=D-404*o,Enone=E);eq.update(('Nfield','Dfield','Enone'));total=o*0
 for kind,names,d in [('i',so,R),('e',eq,K)]:
  assert len(dict(cert[kind]))==len(cert[kind])
  for key,x in cert[kind]:
   w=F(x);assert key in names and (kind=='e' or w>0)
   total+=w*d[key]
 v=F(cert['v']);assert v==F(-98236115,4872) and ar['G121']-ar['G024']/2-total==v*o and len(o)==221
 em={k:F(x)for k,x in cert['e']};assert [em[k]for k in ['Dfield','Nfield','Enone']]==[-F(46558,203),F(9370525,4872),F(184009,696)]
 print('PASS: original-221 joint lower for g-L24:',v,'weights',len(cert['i']),len(cert['e']))
 from math import comb
 for d in range(404,411):
  joint=max(v+em['Dfield']*(d-404),F(-3920139,182)+F(1804,91)*(d-405)+(F(144310,69)+490)/2)
  test=[448*d+F(60*d*d,43)+392*comb(e+1,2)+32*(1386-joint)-196*e-F((16*d-14*e)**2,38-e) for e in range(38)]
  assert max(test)<0
  print('PASS D',d, 'maximum conditional Q upper minus lower',max(test),'at excess',test.index(max(test)))
if __name__=='__main__':
 if len(sys.argv)>1:
  h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificate.json').read_text()))