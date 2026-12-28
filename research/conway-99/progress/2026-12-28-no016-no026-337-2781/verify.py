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
 bp=up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py';st=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sc=st.read_bytes();assert hashlib.sha1(b'blob '+str(len(sc)).encode()+b'\0'+sc).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
f=runpy.run_path(str(st));R,K,z,o=f['cone'](data,bp.read_bytes(),'DT');_,_,ar,D,N,a,b,x,v,L,_=f['replay'](data,bp.read_bytes(),None)
K['noSix']=b[6]
R['do18']=18*19*(2772*o-z['g'])-128*18*D+4*(2*b[0]+b[1]+5*b[2]+4*b[4])
c=json.loads((P/'price.json').read_text());s=F(c['value']);q=0*o;seen=set();n=0
for t,k,vv in c['rows']:
 w=F(vv);assert w and (t,k) not in seen;seen.add((t,k))
 if t=='i': assert w>0;q+=w*R[k];n+=1
 else: assert t=='e';q+=w*K[k]
assert len(o)==221 and q==z['B']-s*o and -(-s.numerator//s.denominator)==2781
print('PASS D=0, genuine T026=0: B>=',s,'=>2781; no 020 bound;',len(seen),'terms,',n,'positive; all 221 coefficients exact')
