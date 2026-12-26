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
 eq.update(('Nfield','Dfield','Enone'))
 assert set(cert)=={'388','389','390'}
 for D0,minL in [(388,11),(389,9),(390,7)]:
  K.update(Nfield=N-5*o,Dfield=D-D0*o,Enone=E);total=o*0
  item=cert[str(D0)]
  for typ,names,source in [('i',so,R),('e',eq,K)]:
   assert len(dict(item[typ]))==len(item[typ])
   for key,weight in item[typ]:
    w=F(weight)
    assert key in names and (typ=='e' or w>0)
    total+=w*source[key]
  v=F(item['v'])
  assert len(o)==221 and ar['G014']/2-total==v*o
  assert minL-1<v<=minL
  orth_need={388:2,389:1,390:0}[D0]
  gap=1000000*D0+130200*minL+744792*orth_need-390861061;assert gap>0;assert orth_need==0 or gap-744792<=0
  print('PASS N=5, D=',D0,'original 221 coordinates, rows',len(item['i']),len(item['e']),'L014 >=',v,'integer',minL,'orthogonals sufficient',orth_need,'excess / 1000000',gap)
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5])
 stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificates.json').read_text()))
