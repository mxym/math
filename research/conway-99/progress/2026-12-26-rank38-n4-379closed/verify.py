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
 eq.update(('Nfield','Dfield','Edata','FULL','Utrue','allJ','Lfield'))
 L=ar['G014']/2;U=ar['G123']-99*o-14*L
 K.update(Nfield=N-4*o,Dfield=D-379*o,Edata=E,FULL=ar['G121']-2772*o,Utrue=U-N,allJ=J-4*o)
 A=ar['G020']/2;B=ar['G333'];C=ar['C028']/2
 specs=[('min20',12,A,'288333/112',0),('max20',12,-A,'-40155823/15594',0),('max333',12,-B,'-1273/7719',1),('12_C028_1',12,C,'704923/1911',2),('12_C028_-1',12,-C,'-34500547/93527',2),('13_C028_1',13,C,'6089035/16464',0),('13_C028_-1',13,-C,'-1341609/3626',0)]
 assert set(cert)=={s[0] for s in specs}
 for tag,ell,obj,v,stage in specs:
  K['Lfield']=L-ell*o; K['G20data']=A-2575*o;K['G333data']=B
  allowed=eq|({'G20data'} if stage>=1 else set())|({'G333data'} if stage>=2 else set())
  pf=cert[tag];total=o*0
  for typ,names,source in [('i',so,R),('e',allowed,K)]:
   assert len(dict(pf[typ]))==len(pf[typ])
   for k,t in pf[typ]:
    x=F(t);assert k in names and (typ=='e' or x>0);total+=x*source[k]
  assert len(o)==221 and F(pf['v'])==F(v) and obj-total==F(v)*o
  print('PASS',tag,'221 coordinates',len(pf['i']),len(pf['e']),v)
 assert 2574<F(288333,112)<=2575<=F(40155823,15594)<2576
 assert 0<F(1273,7719)<1
 assert 368<F(704923,1911)<=F(34500547,93527)<369
 assert 369<F(6089035,16464)<=F(1341609,3626)<370
 print('PASS N=4,D=379: no integer native unoriented raw norm-28 population at either L=12 or 13.')
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificates.json').read_text()))
