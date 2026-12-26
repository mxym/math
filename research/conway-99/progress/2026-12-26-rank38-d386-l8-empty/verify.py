from fractions import Fraction as F
from pathlib import Path
import sys,hashlib,json
def build(args,src,six,earlier,cert0):
 assert hashlib.sha256(six).hexdigest()=='e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3'
 txt=six.decode();needle=' cd=lambda n,d:'
 assert txt.count(needle)==1;txt=txt.replace(needle,' return R,K,so,eq,N,D,o,ar,E,J,ell,C,U,g\n'+needle)
 ns={'__name__':'six_parent'};exec(compile(txt,'pinned-six-layer-parent','exec'),ns)
 R,K,so,eq,N,D,o,ar,E,J,ell,C,U,g=ns['stock'](src,args,earlier,cert0,{})
 K['Dfield']=D-386*o;K['Nfield']=N-4*o;K['Edata']=E;K['LF']=ell-8*o;eq.add('LF');R['16paid']=U-N-16*o;so.add('16paid')
 return R,K,so,eq,o,C,g
if __name__=='__main__':
 import base64,gzip
 p=Path(sys.argv[1]); h=Path(sys.argv[2]);d=Path(sys.argv[3]);b=Path(sys.argv[4]);s=Path(sys.argv[5])
 R,K,so,eq,o,C,g=build([(p/k).read_bytes()for k in ('source.zip','base.py','replay.tar.gz')]+[(h/'joint.b64').read_bytes()],(b/'verify.py').read_bytes(),(s/'verify.py').read_bytes(),(d/'verify_prices.py').read_bytes(),(d/'certificates.json').read_bytes())
 cert=json.loads(Path(__file__).with_name('certificates.json').read_text())
 def check(tag,v):
  r=cert[tag];z=0*o
  for typ,tab,valid in [('i',R,so),('e',K,eq)]:
   assert len(dict(r[typ]))==len(r[typ])
   for key,p in r[typ]:
    x=F(p);assert key in valid and(typ=='e' or x>0);z+=x*tab[key]
  w=F(r['v']);assert len(v)==len(o)==221 and v-z==w*o;print('PASS',tag,w,len(r['i']),len(r['e']));return w
 assert set(cert)=={'g','lo','hi'}
 assert 2770<check('g',g)<=2772
 K['gSat']=g-2772*o;eq.add('gSat')
 lo=check('lo',C);hi=-check('hi',-C);assert 364<lo<=hi<365
 print('PASS D386,L8: occupied true 121 even and at most 2772; no integer neutral native 028 line count')
