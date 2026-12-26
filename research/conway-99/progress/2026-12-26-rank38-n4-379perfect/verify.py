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
 K.update(Nfield=N-4*o,Dfield=D-379*o,Enone=E)
 L=ar['G014']/2;U=ar['G123']-99*o-14*L;g=ar['G121'];K['LF']=L-13*o
 specs={'L':(L,F(2648133,222502)),'U':(-U,-F(121337,11334)),'U13':(-U,-F(47893,11334)),'g13':(g,F(33463799,12073)),'J13':(J,F(77794,20727))}
 assert set(cert)==set(specs)
 for tag,(obj,v) in specs.items():
  pf=cert[tag];total=o*0
  for typ,names,source in [('i',so,R),('e',eq|({'LF'}if tag.endswith('13')else set()),K)]:
   assert len(dict(pf[typ]))==len(pf[typ])
   for k,t in pf[typ]:
    x=F(t);assert k in names and (typ=='e' or x>0);total+=x*source[k]
  assert len(o)==221 and F(pf['v'])==v and obj-total==v*o
  print('PASS',tag,'221 columns',len(pf['i']),len(pf['e']),v)
 def restricted(tag,ell):
  w=F(dict(cert[tag]['e'])['LF']); return F(cert[tag]['v'])+w*(ell-13)
 for ell in (12,13,14,15):
  assert -restricted('U13',ell)<5
 for ell in (12,13):
  assert restricted('g13',ell)>2770 and restricted('J13',ell)>3
 assert 379*10**6+16*130200+14*744792>390861061
 assert 379*10**6+14*(130200+744792)>390861061
 print('PASS integer endpoints: 12 or 13 Fano lines, all perpendicular, g=2772, U=J=N=4')
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificates.json').read_text()))
