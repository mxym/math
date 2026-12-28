from fractions import Fraction as F
from pathlib import Path
from math import comb
import base64,hashlib,runpy,sys,json
P=Path(__file__).resolve().parent
if len(sys.argv)==4:
 az,bp,st=map(Path,sys.argv[1:]);data=az.read_bytes()
else:
 assert len(sys.argv)==1
 up=P.parent
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 bp=up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py';st=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sc=st.read_bytes();assert hashlib.sha1(b'blob '+str(len(sc)).encode()+b'\0'+sc).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
f=runpy.run_path(str(st));base=bp.read_bytes();R,K,z,o=f['cone'](data,base,'T');_,_,ar,D,N,a,b,x,v,L,_=f['replay'](data,base,None)
g=z['g'];K['noSix']=b[6];K['zerobig']=z['B'];R['b3true']=z['T']-b[3]
R['D148sq']=148*D-D-2*sum(b.values());R['doubleReal']=2772*o-8*D-g
C=2*b[0]+b[1]+5*b[2]+4*b[4]
for t in range(1,19):R['do'+str(t)]=t*(t+1)*(2772*o-g)-128*t*D+4*C
E=693*(344*R['atom769']-343*R['atom770']);FA=ar['G014']/2
C1=2*b[0]+b[1]+b[2]+4*b[4]+2*E+9*FA
for t in range(1,19):R['ded'+str(t)]=t*(t+1)*(2772*o-g)-128*t*D+4*C1
cov=[];terms=0
import gzip
raw=gzip.decompress(base64.b64decode(b''.join(q.read_bytes() for q in sorted(P.glob('prices.b64.*')))))
assert hashlib.sha256(raw).hexdigest()=='ccecde2d5aefe9e2884dbb0b97acf4d671b34727db382e318339da2ecc2ba15f'
for cert in json.loads(raw):
 lo,hi=cert['lo'],cert['hi'];assert 1<=lo<=hi<=148
 rr=dict(R);kk=dict(K);h=min(lo,7)
 cap=cert['cap'];assert cap==({1:155,3:137,4:143}.get(lo,145))
 rr['orth20']=F(5*cap,12)*L[20]-v[((20,20,32),0)]
 rr['edgeUnion']=(2772-2*(32*h-5*comb(h,2)))*o-g
 if lo==hi:kk['dEq']=D-lo*o;kk['bEq']=sum(b.values())-comb(lo,2)*o
 else:
  rr['dLo']=D-lo*o;rr['dHigh']=hi*o-D
  rr['secantD']=(lo+hi-1)*D-lo*hi*o-2*sum(b.values())
 val=F(cert['value']);tot=0*o;seen=set()
 for t,k,y in cert['rows']:
  w=F(y);assert w and (t,k)not in seen;seen.add((t,k))
  if t=='i':assert w>0;tot+=w*rr[k]
  else:assert t=='e';tot+=w*kk[k]
 assert len(o)==221 and val>cap and tot==L[20]-val*o
 print('PASS',lo,hi,'L>=',val,'>',cap,len(seen),'terms')
 cov+=list(range(lo,hi+1));terms+=len(seen)
assert cov==[1,*range(3,149)]
print('PASS all positive D other than the pair D=2 covered with the stated caps;',terms,'terms, 221 exact component identities on every interval')
