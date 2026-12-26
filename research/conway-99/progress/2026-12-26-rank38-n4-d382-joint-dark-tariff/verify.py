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

 eq.update(('Nfield','Dfield','Edata'))
 K.update(Nfield=N-4*o,Dfield=D-382*o)
 L=ar['G014']/2;U=ar['G123']-99*o-14*L
 W=49896*R['atom1913']+16632*R['atom2837']
 for tag,e,k,bnd in [('382E0',0,3,F(345719472066,2893793483)),('382E2',2,2,F(329213909230,9996227059))]:
  K['Edata']=E-e*o
  R['threeDark']=k*(390861061*o-1000000*D-874992*L)+744792*(U-N)
  so.add('threeDark');obj=264*N-W+(20*J if e==0 else -119*E);pf=cert[tag];total=0*o
  for ty,keys,rows in [('i',so,R),('e',eq,K)]:
   assert len(dict(pf[ty]))==len(pf[ty])
   for n,s in pf[ty]:
    v=F(s);assert n in keys and (ty=='e' or v>0);total+=v*rows[n]
  assert len(o)==221 and F(pf['v'])==bnd>0 and obj-total==bnd*o
  print('PASS',tag,'all 221 coordinates;',len(pf['i']),'positive +',len(pf['e']),'signed; strict gap',bnd)
 assert set(cert)=={'382E0','382E2'}
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificates.json').read_text()))
