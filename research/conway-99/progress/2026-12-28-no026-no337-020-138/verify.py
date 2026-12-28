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
sc=st.read_bytes();assert hashlib.sha1(b'blob '+str(len(sc)).encode()+b'\0'+sc).hexdigest() in {'774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30'}
f=runpy.run_path(str(st));base=bp.read_bytes();R,K,z,o=f['cone'](data,base,'T');_,_,ar,D,N,a,b,x,v,L,_=f['replay'](data,base,None)
g=z['g'];K['noSix']=b[6];K['zerobig']=z['B'];R['b3true']=z['T']-b[3]
R['D148sq']=148*D-D-2*sum(b.values());R['doubleReal']=2772*o-8*D-g
C=2*b[0]+b[1]+5*b[2]+4*b[4]
for t in range(1,19):R['do'+str(t)]=t*(t+1)*(2772*o-g)-128*t*D+4*C
E=693*(344*R['atom769']-343*R['atom770']);FA=ar['G014']/2
C1=2*b[0]+b[1]+b[2]+4*b[4]+2*E+9*FA
for t in range(1,19):R['ded'+str(t)]=t*(t+1)*(2772*o-g)-128*t*D+4*C1

import gzip
raw=gzip.decompress(base64.b64decode(b''.join(q.read_bytes() for q in sorted(P.glob('prices.b64.*')))))
assert hashlib.sha256(raw).hexdigest()=='e136072948efb70310fc7e12c033e302a2bc0d81320adeba1da6651c2c0242b7'
W=324*N+2*sum(i*i*n for i,n in a.items())-F(81,11)*(N+2*sum(a.values()))
J=ar['C222'];G=ar['G226'];cov=[];terms=0
for cert in json.loads(raw):
 lo,hi,cap,ja,jb,mo=(cert[k] for k in ('lo','hi','cap','jmin','jmax','mo'))
 assert (lo,hi,cap,mo)==(2,2,141,0) and 0<=ja<=jb<=42
 r=dict(R);k=dict(K)
 r['orth20']=F(5*cap,12)*L[20]-v[((20,20,32),0)]
 r['edgeUnion']=2654*o-g
 k['dEq']=D-2*o;k['bEq']=sum(b.values())-o
 if ja==jb:k['Jfixed']=J-ja*o
 else:r['Jlo']=J-ja*o;r['Jup']=jb*o-J
 r['trXtrue']=W
 val=F(cert['value']);acc=0*o;ids=set()
 for ty,key,wt in cert['rows']:
  w=F(wt);assert w and (ty,key)not in ids;ids.add((ty,key))
  if ty=='e':acc+=w*k[key];continue
  assert ty=='i' and w>0
  if key.startswith('old226/'):
   _,m,t=key.split('/',2);m=int(m);t=F(t);assert 1<=m<=ja and t>0
   hb=F(23716*m+1225*m*(m-1),81)-F(23716*m*m,81*44)
   row=196*G+t*W+hb/t*o-14*m*N
  else:row=r[key]
  acc+=w*row
 assert len(o)==221 and acc==L[20]-val*o and val>141
 print('PASS J',ja,jb,'under L<=141:',val,'terms',len(ids),'integer >=',-(-val.numerator//val.denominator))
 cov+=list(range(ja,jb+1));terms+=len(ids)
assert cov==list(range(43)) and terms==903
print('PASS eight original-221 certificates,',terms,'terms; D=2 B=0 gives L>=142; all D B=0 gives L>=138 by previous D concentration.')
