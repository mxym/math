"""Independent exact replay, Python standard library."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import json,runpy,sys,base64,hashlib
p=Path(__file__).resolve().parent; up=p.parent
if len(sys.argv)==4:az,b,s=map(Path,sys.argv[1:]);dat=az.read_bytes()
else:
 assert len(sys.argv)==1
 dat=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 b=up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py';s=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sb=s.read_bytes();assert hashlib.sha1(b'blob '+str(len(sb)).encode()+b'\0'+sb).hexdigest()in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
r,k,ar,D,N,a,b,x,v,L,o=runpy.run_path(str(s))['replay'](dat,b.read_bytes(),None)
B=ar['G337'];g=ar['G121'];T=L[26]-4*g;FF=ar['G014']/2
k['B0']=B;k['b3']=b[3];k['b6']=b[6]
r['active']=2772*o-g-8*D;r['Dceil']=141*o-D;r['Fmax']=11*o-FF
X=v[(16,24,32),0];Y=v[(22,24,26),0];V=v[(20,26,26),0]
r['EextraV']=9*g+48*T+V-a[5];r['allunitboxes']=1128*T-Y-V
M=sum(tr.count(16)*y for (tr,ii),y in v.items()if isinstance(tr,tuple))
Z0,Z1,Z2=[v[(16,28,28),ii]for ii in range(3)];t=v['c',10];H=ar['C028']/2;c4=v['c',4]
T0,T1=v[(20,24,28),1],v[(20,24,28),0];U0,U1=v[(22,22,28),1],v[(22,22,28),0]
# These are rows 9 and 38 (zero-based) of the published 103 Witt-multiplicity forms.
r['form/9,0,0']=5*T0+63*L[24]-6*(a[6]-X-Y)
r['form/38,0,0']=2*T0+360*L[24]-21*(a[6]-X-Y)
# 028: degree-five triangle-free core + isolated triangles, alpha<=7. Recompute
# every necessary lower endpoint independently from the degree-sum recurrence.
def chart():
 inf=999999;lo=[[inf]*45 for j in range(8)];lo[0][0]=0
 for aa in range(1,8):
  for n in range(45):
   if n<=aa:lo[aa][n]=0;continue
   rows=[(h,h*h+lo[aa-1][n-1-h])for h in range(min(5,aa,n-1)+1)if lo[aa-1][n-1-h]<inf]
   dp={0:0}
   for _ in range(n):
    nd={}
    for h,c in rows:
     for s,bv in dp.items():nd[s+h]=min(nd.get(s+h,inf),bv+c)
    dp=nd
   lo[aa][n]=min((s//2 for s,bv in dp.items()if s%2==0 and bv<=n*(s//2)),default=inf)
 return [(n,min(3*j+lo[7-j][n-3*j]for j in range(min(7,n//3)+1)))for n in range(43)]
ch=chart();assert [n for n,lo in ch if lo<=5*n//2]==list(range(26))
def minor(key):
 head,term=key.split('/');ww=list(map(int,term.split(',')))
 if head=='RamSplit':
  ii,c,d,j,bb=ww
  for n,lo in ch:
   hi=min(comb(n,2),5*n//2,141)
   if lo<=hi:assert min(c*n+d*de+j*comb(n,2)+bb for de in (lo,hi))>=0
  ns,ds,ps,axes=((c4,Z1+2*Z2,T0+U0+Z1+2*Z2,H),(a[4]-c4,2*Z0+Z1,T1+U1+2*Z0+Z1,L[28]-H))[ii]
  return c*ns+d*ds+j*ps+bb*axes
 if head=='z1class':al,*w=ww;assert al==6;field=Z1
 elif head=='splithull':w=ww;field=M-Z0-Z2
 elif head=='halfW':i,*w=ww;assert i==1 and w[4]>=0;field=v[(16,20,36),0]
 elif head=='o6geo':j,i,*w=ww;assert i==j==0 and w[4]>=0;field=M-Z0-Z1-Z2
 else:raise KeyError(key)
 for n in range(11):
  u=max(0,n-9)
  for ti in range(min(6,n-2*u)+1):
   if ti==6 and n!=ti:continue
   d,h=divmod(n-ti,6-ti)if ti!=6 else(0,0)
   if head=='o6geo':bounds=((6-ti)*comb(d,2)+d*h,comb(n-ti,2))
   elif head=='halfW':bounds=(u,comb(n-ti,2))
   elif head=='z1class':bounds=(0,d*comb(6-ti,2)+comb(h,2))
   else:bounds=(0,comb(n-ti,2))
   for h in bounds:assert sum(i*j for i,j in zip(w,(n,ti,comb(n,2),comb(ti,2),h,1)))>=0
 return sum(i*j for i,j in zip(w,(a[10],t,M,Z2,field,D)))
z=json.loads((p/'price.json').read_text());q=F(z['value']);acc=q*o;ids=set()
for tag,key,coeff in z['rows']:
 w=F(coeff);assert (tag,key)not in ids and w;ids.add((tag,key))
 if tag=='i':
  assert w>0
  if key not in r:r[key]=minor(key)
  acc+=w*r[key]
 else:assert tag=='e';acc+=w*k[key]
assert len(ids)==129 and len(acc)==221 and acc==T and q==F(730860225543045437464236101688233754601,43414888903017956756014218856805311890) and q>1
print('PASS 129 nonzero terms, 221 exact coordinates; assuming T=1 gives T >=',q,'>1. Only T=1 is excluded.')
