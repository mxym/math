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
 K.update(Nfield=N-4*o,Dfield=D-380*o,Edata=E)
 L=ar['G014']/2;C=ar['C028']/2;g=ar['G121'];H=ar['G222'];v339=ar['C339']
 R['Lcap14']=14*o-L;so.add('Lcap14')
 K.update(Lfield=L-10*o,FULL=g-2772*o,H20=H-20*o,C339235=v339-235*o)
 names=["GC339top","Gg","L10g","L10Htop","L10C28lo","L10C28hi","MCminusLlow","MCminusLupper","MHoffmanmax","MG228max"]
 values=["-60217161/255241","33348593/12073","573409/207","-2239/108","2010713/5488","-2946995/8036","1955273/5488","-483465817/1351448","-117763/33316","-235526/25493"]
 obs=[-v339,g,g,-H,C,-C,C-L,L-C,2*L-H,-ar['G228']]
 assert set(cert)==set(names)
 for tag,co,vs in zip(names,obs,values):
  allowed=eq.copy()
  if tag.startswith('L10'):allowed.add('Lfield')
  if tag in ('L10C28lo','L10C28hi'):allowed|={'FULL','H20','C339235'}
  total=0*o;pf=cert[tag]
  for ty,source,keys in [('i',R,so),('e',K,allowed)]:
   assert len(pf[ty])==len(dict(pf[ty]))
   for k,w in pf[ty]:
    w=F(w);assert k in keys and (ty=='e' or w>0);total+=w*source[k]
  assert co-total==F(vs)*o and F(pf['v'])==F(vs) and len(o)==221
  print('PASS',tag,len(pf['i']),len(pf['e']),vs)
 # The following affine rows were proved on raw coordinates by the predecessor.
 assert F(2648133,222502)-F(40414,15893)>9
 assert F(121337,11334)+F(56749,5667)<21
 assert 380000000+17*130200+12*744792>390861061
 assert F(47893,11334)+F(56749,5667)+F(854,5667)*(16-13)<15
 assert 380000000+15*130200+12*744792>390861061
 assert F(60217161,255241)<236 and F(33348593,12073)>2762
 assert F(573409,207)>2770 and F(2239,108)<21
 assert 366<F(2010713,5488)<=F(2946995,8036)<367
 assert 356<F(1955273,5488)<=F(483465817,1351448)<358
 assert F(117763,33316)<4 and F(235526,25493)<10
 print('PASS D=380: L=10 excluded; L=11..14, all L+333 native true 028s have matching shores, g>=2764.')
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),{k:v for name in ('prices1.json','prices2.json') for k,v in json.loads((Path(__file__).resolve().parent/name).read_text()).items()})
