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
 K['Nfield']=N-4*o;K['Dfield']=D-379*o;eq.update(('Nfield','Dfield'))
 assert len(dict(cert['i']))==len(cert['i']) and len(dict(cert['e']))==len(cert['e'])
 ww=dict(cert['e']); a=F(ww['Dfield']); b=F(ww['Nfield']); v=F(cert['v'])
 assert (v,a,b)==(F(-304004,424977),F(-64856,60711),F(3718523,424977))
 total=0*o
 for typ,names,source in [('i',so,R),('e',eq,K)]:
  for k,t in cert[typ]:
   x=F(t);assert k in names and (typ=='e' or x>0);total+=x*source[k]
 assert len(o)==221 and -E-total==v*o
 lim=[(-v-a*(d-379)).__floor__() for d in range(379,384)]
 assert lim==[0,1,2,3,4]
 print('PASS original 221 all identities; floors for N=4 and D=379..383 =',lim,'hence even ceilings 0,0,2,2,4')
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificate.json').read_text()))
