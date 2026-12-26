
from fractions import Fraction as F
from pathlib import Path
import sys,hashlib,json
def model(data,parent,cert):
 SIX_BASE="e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3"
 p,h,d,b,s=data;src=(s/'verify.py').read_bytes();assert hashlib.sha256(src).hexdigest()==SIX_BASE
 txt=src.decode();needle=' cd=lambda n,d:'
 assert txt.count(needle)==1
 ns={'__name__':'raw'};exec(compile(txt.replace(needle,' return R,K,so,eq,N,D,o,ar,E,J,ell,U,g\n'+needle),'source-parent','exec'),ns)
 R,K,so,eq,N,D,o,ar,E,J,ell,U,g=ns['stock']((b/'verify.py').read_bytes(),[(p/k).read_bytes()for k in ('source.zip','base.py','replay.tar.gz')]+[(h/'joint.b64').read_bytes()],(d/'verify_prices.py').read_bytes(),(d/'certificates.json').read_bytes(),{})
 V=ar['G228'];assert V==344*ar['U228']
 # All named parameters (including Wgap) explicitly change sign as they vary -- not assumed nonnegative.
 P={'Dfield':D-386*o,'Nfield':N-4*o,'Edata':E,'LF':ell-9*o,'markPaid':U-N-20*o,'physicalW':R['physicalW'],'121all':2772*o-g}
 so-=set(P)|{'fourFields'};eq-=set(P)
 z=-V;terms={}
 for t,src,valid in [('i',R,so),('e',K,eq)]:
  assert len(dict(cert[t]))==len(cert[t])
  for k,p in cert[t]:
   q=F(p)
   if k in P:terms[k]=q;z-=q*P[k]
   else:assert k in valid and(t=='e'or q>0);z-=q*src[k]
 assert z==F(cert['v'])*o and len(z)==221
 expected={'Dfield':-F(3388,247),'Nfield':F(66135,494),'Edata':F(15533,4446),'LF':-F(1400,247),'markPaid':F(164,247),'physicalW':F(49,684),'121all':F(414,247)}
 assert terms==expected and F(cert['v'])==-F(1150,247)
 print('PASS all parameters unrolled: original 221 coordinates, unrestricted N,D,L,E,U,g, signed W excess')
def ceil(x):return -((-x.numerator)//x.denominator)
def bound(n,e,l):
 # At E=0, Wgap>=0;. otherwise W>=264N-119E, J<=N+E.
 w=0 if e==0 else -119*e-20*(n+e)
 demand=0 if l<=8 else 16 if l==9 else 24
 # U>=N, g<=2772, true V>=demand; solve the certificate for D.
 a=247*demand-1150-1400*(l-9)-164*20+F(66135,2)*(n-4)+F(247*15533,4446)*e+F(247*49,684)*w
 return ceil(386+a/3388)
if __name__=='__main__':
 args=list(map(Path,sys.argv[1:]));assert len(args)==6
 c=json.loads((args[0]/'certificates.json').read_text())['228max9']
 model(args[1:],args[0],c)
 exp=[[350,349,349,349,348,348,347,347,347,347,347],[360,359,359,358,358,358,357,357,356,357,357],[369,369,369,368,368,367,367,366,366,367,367],[368,368,367,367,367,366,366,365,365,366,366],[379,379,378,378,377,377,377,376,376,377,377],[378,377,377,377,376,376,375,375,375,375,376]]
 i=0
 for n in range(4):
  for e in range(0,n+1,2):
   arr=[bound(n,e,l)for l in range(11)];print('necessary D floor',n,e,arr);assert arr==exp[i];i+=1
 assert i==len(exp)
