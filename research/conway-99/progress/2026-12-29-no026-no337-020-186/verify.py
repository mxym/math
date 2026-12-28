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
assert hashlib.sha256(raw).hexdigest()=='1aeeb91ad47fd35751afb593054f1ce0c077ec2cbc5d32a8c499afb5c7839439'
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
R['odd5/20,0,1,1,-1']=312*a[8]+20*v[(16,20,36),0]-8*v[(20,22,30),0]+v[(20,24,28),0]-48*v[(20,24,28),1]
R['odd']=R['odd5/20,0,1,1,-1']
X=v[(16,24,32),0];T0=v[(20,24,28),1];T1=v[(20,24,28),0]
R['cover20']=20*L[24]+X-a[6]
for t in range(1,5):R['wt/t'+str(t)]=T0+T1+(5*t*(t+1)//2)*L[24]-t*(a[6]-X)
for c,w,t,m in [(4,2,1,30),(9,3,1,90),(9,9,4,45),(15,12,5,90),(5,4,0,60)]:
 R['quality/'+','.join(map(str,(c,w,t,m)))]=w*T0+t*T1+m*L[24]-c*(a[6]-X)
coverage=set()
for cert in json.loads(raw):
 lo,hi,cap,ja,jb,mo=(cert[k] for k in ('lo','hi','cap','jmin','jmax','mo'))
 assert cap==185 and mo==1 and 1<=lo<=hi<=148 and 0<=ja<=jb<=42
 r=dict(R);k=dict(K);h=min(lo,7)
 r['orth20']=F(5*cap,12)*L[20]-v[((20,20,32),0)]
 r['edgeUnion']=(2772-2*(32*h-5*comb(h,2)))*o-g
 if lo==hi:k['dEq']=D-lo*o;k['bEq']=sum(b.values())-comb(lo,2)*o
 else:r['dLo']=D-lo*o;r['dHigh']=hi*o-D;r['secantD']=(lo+hi-1)*D-lo*hi*o-2*sum(b.values())
 if ja==jb:k['Jfixed']=J-ja*o
 else:r['Jlo']=J-ja*o;r['Jup']=jb*o-J
 r['trXtrue']=W
 val=F(cert['value']);acc=0*o;ids=set()
 for ty,key,wt in cert['rows']:
  w=F(wt);assert w and (ty,key)not in ids;ids.add((ty,key))
  if ty=='e':acc+=w*k[key];continue
  assert ty=='i' and w>0
  if key.startswith('mot/'):
   _,m,t=key.split('/',2);m=int(m);t=F(t);assert 1<=m<=ja and t>0
   trmin,varmax=metrics(m)
   row=98*G+t*W+(varmax/t)*o-F(9,11)*trmin*N
  else:row=r[key]
  acc+=w*row
 assert len(o)==221 and acc==L[20]-val*o and val>185
 cells={(d,j) for d in range(lo,hi+1)for j in range(ja,jb+1)};assert not coverage&cells;coverage|=cells;terms+=len(ids)
 print('PASS D',lo,hi,'J',ja,jb,'conditional L >=',val,'terms',len(ids))
assert coverage=={(d,j)for d in range(1,149)for j in range(43)} and terms==2939
print('PASS all',len(coverage),'integer stock pairs, 24 certificates,',terms,'multipliers; no026 face B=0 gives L>=186 (D=0 already impossible).')
