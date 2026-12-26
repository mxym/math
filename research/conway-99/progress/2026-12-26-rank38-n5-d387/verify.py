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
 eq.update(('Nfield','Dfield','Enone'))
 assert set(cert)=={'f','j'}
 K.update(Nfield=N-5*o,Dfield=D-387*o,Enone=E)
 for tag,v,co in [('f',F(165175,6832),ar['G014']/2),('j',F(12301,296695),J)]:
  total=0*o; item=cert[tag]
  for typ,names,source in [('i',so,R),('e',eq,K)]:
   assert len(dict(item[typ]))==len(item[typ])
   for key,weight in item[typ]:
    w=F(weight);assert key in names and (typ=='e' or w>0)
    total+=w*source[key]
  assert F(item['v'])==v and len(o)==221 and co-total==v*o
  print('PASS original 221',tag,'>=',v,'rounded',v.__ceil__(),len(item['i']),len(item['e']))
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5])
 stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificates.json').read_text()))
