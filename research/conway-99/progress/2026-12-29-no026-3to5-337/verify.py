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
g=z['g']
import gzip
raw=gzip.decompress(base64.b64decode(b''.join(q.read_bytes() for q in sorted(P.glob('prices.b64.*')))))
assert hashlib.sha256(raw).hexdigest()=='c5e9d1f738d0fd0236b3ca86e78d9241311b6784b7bff65c5b8c999fd7dfd1d3'
W=324*N+2*sum(i*i*n for i,n in a.items())-F(81,11)*(N+2*sum(a.values()))
J=ar['C222'];G=ar['G226'];cov=[];terms=0

from itertools import combinations
from functools import lru_cache
@lru_cache(None)
def metrics(m):
 assert 1<=m<=42
 if m<=5:
  trmin=None;varmax=None;tuples=list(combinations(range(m),2))
  for mask in range(1<<len(tuples)):
   G9=[[154*int(i==j) for j in range(m)]for i in range(m)]
   B2=[[2*int(i==j) for j in range(m)]for i in range(m)]
   for n,(i,j) in enumerate(tuples):
    adj=mask>>n&1
    G9[i][j]=G9[j][i]=28 if adj else -35
    B2[i][j]=B2[j][i]=1 if adj else -1
   T=[[sum(B2[i][k]*G9[k][j]for k in range(m))for j in range(m)]for i in range(m)]
   tr=sum(T[i][i]for i in range(m));q=sum(T[i][j]*T[j][i] for i in range(m) for j in range(m))
   lo=F(tr,18);hi=F(44*q-tr*tr,44*18**2)
   trmin=lo if trmin is None else min(trmin,lo)
   varmax=hi if varmax is None else max(varmax,hi)
  return trmin,varmax
 lo=F(154*m+28*comb(m,2),9)
 return lo,F((154+35*(m-1))**2*m*(m+3),81*4)-lo**2/44
coverage=set()
for c in json.loads(raw):
 lo,hi,cap,ja,jb,mo=(c[k] for k in ('lo','hi','cap','jmin','jmax','mo'))
 assert lo==hi and (lo,ja,jb) in {(4, 3, 5), (3, 6, 42), (3, 0, 2), (3, 3, 5), (5, 6, 42), (4, 6, 42)} and cap==0 and (ja,jb) in ((0,2),(3,5),(6,42)) and mo==1
 r=dict(R);k=dict(K);h=lo
 r['edgeUnion']=(2772-2*(32*h-5*comb(h,2)))*o-g
 k['dEq']=D-lo*o
 r['Jlo']=J-ja*o
 r['trXtrue']=W
 H0=ar['C028']/2; z0=sum(j*v[(16,28,28),j]for j in range(3))
 r['028nativeHi']=21*H0+F(hi+11,2)*z0-v[(20,24,28),1]-v[(22,22,28),1]
 val=F(c['value']);acc=0*o;ids=set()
 for ty,key,wt in c['rows']:
  w=F(wt);assert w and (ty,key)not in ids;ids.add((ty,key))
  if ty=='e':acc+=w*k[key];continue
  assert ty=='i' and w>0
  if key.startswith('mot/'):
   _,m,t=key.split('/',2);m=int(m);t=F(t);assert 1<=m<=ja and t>0
   trmin,varmax=metrics(m);row=98*G+t*W+(varmax/t)*o-F(9,11)*trmin*N
  else:row=r[key]
  acc+=w*row
 assert len(o)==221 and acc==z['B']-val*o and val>{(3,0):558,(3,3):1521,(3,6):2566,(4,3):616,(4,6):1638,(5,6):658}[lo,ja]
 assert ('i','028nativeHi') in ids
 cell={(lo,j)for j in range(ja,jb+1)};assert not coverage&cell;coverage|=cell;terms+=len(ids)
 print('PASS D=',lo,'J',ja,jb,'B >=',val,'nonzero terms',len(ids))
assert coverage=={(i,j)for i,a,b in [(3, 0, 2), (3, 3, 5), (3, 6, 42), (4, 3, 5), (4, 6, 42), (5, 6, 42)]for j in range(a,b+1)} and terms==733
print('PASS six exact original-221 prices;',terms,'terms; no L20 bound; B=0 implies D>=4, and at D=4,5 restricts J.')
