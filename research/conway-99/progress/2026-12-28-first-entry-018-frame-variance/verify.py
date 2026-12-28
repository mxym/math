from fractions import Fraction as F
from pathlib import Path
import base64,hashlib,runpy,sys,json
P=Path(__file__).resolve().parent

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

ns=N+2*sum(a.values());tr=324*N+2*sum(j*j*v for j,v in a.items())-F(324,44)*ns
C=F(1296,693)*ns+F(2,7)*tr
want={(115,0):143203,(125,0):118285,(150,0):93375,(200,0):50113,(115,34):3340,(125,26):9444,(150,20):8704,(200,10):7175}
for cap,kcut in sorted(want):
 R['Lcap']=cap*o-L[20];R['orth20']=F(5*cap,12)*L[20]-vs[((20,20,32),0)]
 c=json.loads((P/('frame-%d-%d.json'%(cap,kcut))).read_text());r=F(c['value']);assert -(-r.numerator//r.denominator)==want[cap,kcut]
 val=0*o;pay=F(0);seen=set()
 for typ,k,yy in c['rows']:
  q=F(yy);assert q and (typ,k)not in seen;seen.add((typ,k))
  if typ=='i':
   assert q>0
   if k.startswith('frm/'):
    _,a1,b1=k.split('/');i,j=int(a1),int(b1);assert i>j>=0;p1=i*(i+1);p2=j*(j+1)
    val+=q*(C-36*(2*i+1)*N+(p1-p2)*(1386*o-g/2)+693*p2*o);pay+=2*(i-j)*q
   else:val+=q*R[k]
  else:assert typ=='e';val+=q*K[k]
 assert pay==1 and len(val)==221 and val==-r*o-kcut*N
 print(f'PASS L<={cap}: R-{kcut}N >= {r} => {want[cap,kcut]}, exact 221 residuals and R coefficient; {len(seen)} terms')
