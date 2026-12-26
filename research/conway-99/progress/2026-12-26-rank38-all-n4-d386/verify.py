from fractions import Fraction as F
from pathlib import Path
import sys,hashlib,json
def build(args,src,six,earlier,cert0):
 assert hashlib.sha256(six).hexdigest()=='e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3'
 txt=six.decode();needle=' cd=lambda n,d:'
 assert txt.count(needle)==1;txt=txt.replace(needle,' return R,K,so,eq,N,D,o,ar,E,J,ell,C,U,g\n'+needle)
 ns={'__name__':'six_parent'};exec(compile(txt,'pinned-six-layer-parent','exec'),ns)
 R,K,so,eq,N,D,o,ar,E,J,ell,C,U,g=ns['stock'](src,args,earlier,cert0,{})

 assert ar['G228']==344*ar['U228'] and len(ar['G228'])==221
 K['Dfield']=D-386*o;K['Nfield']=N-4*o;K['Edata']=E;eq.add('LF')
 return R,K,so,eq,N,o,U,ell,ar['G228']
if __name__=='__main__':
 import base64,gzip
 p=Path(sys.argv[1]); h=Path(sys.argv[2]);d=Path(sys.argv[3]);b=Path(sys.argv[4]);s=Path(sys.argv[5])
 R,K,so,eq,N,o,U,ell,V=build([(p/k).read_bytes()for k in ('source.zip','base.py','replay.tar.gz')]+[(h/'joint.b64').read_bytes()],(b/'verify.py').read_bytes(),(s/'verify.py').read_bytes(),(d/'verify_prices.py').read_bytes(),(d/'certificates.json').read_bytes())
 cert=json.loads(Path(__file__).with_name('certificates.json').read_text())
 def check(tag,v):
  r=cert[tag];z=0*o
  for typ,tab,valid in [('i',R,so),('e',K,eq)]:
   assert len(dict(r[typ]))==len(r[typ])
   for key,p in r[typ]:
    x=F(p);assert key in valid and(typ=='e' or x>0);z+=x*tab[key]
  w=F(r['v']);assert len(v)==len(o)==221 and v-z==w*o;print('PASS',tag,w,len(r['i']),len(r['e']));return w
 assert set(cert)=={'228max9','228max10'}
 for l,pay,v,need in [(9,20,F(1150,247),6),(10,24,F(1894,247),24)]:
  K['LF']=ell-l*o;R['markPaid']=U-N-pay*o;so.add('markPaid')
  assert -check('228max'+str(l),-V)==v<need
 print('PASS true 228 inventory incompatible with each remaining N4,D386,L=9/10')
