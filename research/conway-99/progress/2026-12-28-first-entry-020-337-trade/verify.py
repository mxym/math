"""Verify exact original-221 identities and the non-linear physical 020 stock, without a solver."""
import base64,hashlib,json,runpy,sys
from fractions import Fraction as F
from pathlib import Path
P=Path(__file__).resolve().parent
if len(sys.argv)==4:
 az,bp,st=map(Path,sys.argv[1:]);data=az.read_bytes()
else:
 assert len(sys.argv)==1
 up=P.parent
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes() for i in range(13)))
 bp=up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py'
 st=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
s=st.read_bytes();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
f=runpy.run_path(str(st));base=bp.read_bytes()
R,K,z,o=f['cone'](data,base,'T')
_,_,ar,D,N,a,b,x,vs,L,_=f['replay'](data,base,None)
T,B,g=z['T'],z['B'],z['g'];K['noSix']=b[6];R['b3true']=T-b[3]
R['D148sq']=148*D-D-2*sum(b.values());R['doubleReal']=2772*o-8*D-g
Q=vs[((20,20,32),0)]
lines=[]
for cap,lam in ((23,100),(124,20),(124,24)):
 c=json.loads((P/('priced20-%d-%d.json'%(cap,lam))).read_text())
 r=F(c['value']); tot=o*0;ni=0;used=set();nu=None
 # The price as a vector is an identity. This is the only row whose sign depends on cap.
 R['mx20twice']=F(cap-1,2)*L[20]-Q
 for typ,k,q in c['rows']:
  q=F(q);assert q and (typ,k)not in used;used.add((typ,k))
  if typ=='i':
   assert q>0;ni+=1;tot+=q*R[k]
   if k=='mx20twice':nu=q
  else:assert typ=='e';tot+=q*K[k]
 assert len(tot)==221 and tot==B+lam*L[20]-r*o and nu is not None
 c2=nu/2;c1=lam-cap*c2;assert c1>0 and c2>0
 lines.append((c2,c1,r))
 print('PASS exact whole graph: B +',c1,'L +',c2,'L^2 >=',r,';',len(used),'rows;',ni,'strictly positive')
def ceiling(x):return -(-x.numerator//x.denominator)
def lower(n):return max([0]+[ceiling(r-c1*n-c2*n*n)for c2,c1,r in lines])
assert lower(0)==2430
assert all(lower(n)>0 for n in range(113));assert lower(113)==0
assert min((lower(n)+22*n,n)for n in range(109))==(2395,1)
assert 22*109>2395
print('PASS L=0 => B>=2430; B=0 => L>=113; B+22L>=2395. Neither variable is assumed generally absent.')
