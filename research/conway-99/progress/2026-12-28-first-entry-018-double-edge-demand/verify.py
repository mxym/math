from fractions import Fraction as F
from pathlib import Path
import base64,hashlib,runpy,sys,json
P=Path(__file__).resolve().parent
runpy.run_path(str(P/'support.py'))
if len(sys.argv)==4:
 az,bp,st=map(Path,sys.argv[1:]);data=az.read_bytes()
else:
 assert len(sys.argv)==1
 up=P.parent
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 bp=up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py'
 st=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sc=st.read_bytes();assert hashlib.sha1(b'blob '+str(len(sc)).encode()+b'\0'+sc).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
f=runpy.run_path(str(st));base=bp.read_bytes()
R,K,z,o=f['cone'](data,base,'T')
_,_,ar,D,N,a,b,x,vs,L,_=f['replay'](data,base,None)
B=z['B'];g=z['g'];T=z['T']
K['noSix']=b[6];K['Bzero']=B;R['b3true']=T-b[3]
R['D148sq']=148*D-D-2*sum(b.values());R['doubleReal']=2772*o-8*D-g
js=[0,1,2,3,4,5,6,7,8,10]
Smax=sum(w*a[j]for j,w in zip(js,[0,2,8,12,28,35,42,63,96,160]))+18*ar['G228']+3*ar['G339']
Cup=(522*N+2*Smax)/7
for cap,t,floor in [(115,750,101631),(125,630,57396),(150,480,26077)]:
 R['Lcap']=cap*o-L[20];R['orth20']=F(5*cap,12)*L[20]-vs[((20,20,32),0)]
 ds='Dinc8/'+str(t)
 R[ds]=Cup+(t*(t+1)//2)*(1386*o-g/2)-36*t*N
 c=json.loads((P/('pay018-%d.json'%cap)).read_text());r=F(c['value']);assert -(-r.numerator//r.denominator)==floor
 tot=0*o;pay=F(0);seen=set()
 for typ,k,yy in c['rows']:
  q=F(yy);assert q and (typ,k)not in seen;seen.add((typ,k))
  if typ=='i':
   assert q>0;tot+=q*R[k]
   if k==ds:pay+=q*t
  else:assert typ=='e';tot+=q*K[k]
 assert pay==1 and len(tot)==221 and tot==-r*o
 print('PASS cap',cap,'R>=',r,'=>',floor,'; every 221 residual zero and physical R coefficient 1;',len(seen),'terms')
