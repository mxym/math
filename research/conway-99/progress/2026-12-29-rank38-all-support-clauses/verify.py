"""All rank-38 palettes; no appearance or absence equality is ever introduced."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import hashlib,base64,sys,runpy,json
p=Path(__file__).resolve().parent
if len(sys.argv)==4:
 data=Path(sys.argv[1]).read_bytes();base=Path(sys.argv[2]).read_bytes();stock=Path(sys.argv[3])
else:
 assert len(sys.argv)==1;up=p.parent
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 base=(up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py').read_bytes()
 stock=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sb=stock.read_bytes();assert hashlib.sha1(b'blob '+str(len(sb)).encode()+b'\0'+sb).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
r,k,ar,D,N,a,b,x,vs,L,o=runpy.run_path(str(stock))['replay'](data,base,None)
assert not any(n in k for n in ('B0','Fabs','Babs','W0','Ecap')) and not any(n.startswith('absent')for n in k)
Fa=ar['G014']/2;g=ar['G121'];B=ar['G337'];A125=344*ar['U125'];A127=344*ar['U127']
r['FM']=ar['G222']-2*Fa;r['highF']=54*o-Fa;r['hiD']=141*o-D;r['a10']=12*D-a[10]
r['M16']=11*a[10]-2*sum(tr.count(16)*v for (tr,j),v in vs.items()if isinstance(tr,tuple))
H=ar['C028']/2;T0=vs[(20,24,28),1];U0=vs[(22,22,28),1];z0=sum(j*vs[(16,28,28),j]for j in range(3))
r['025']=25*H-vs['c',4];r['H0']=21*H+9*z0-T0-U0
r['secD']=140*D-2*sum(b.values());r['rank44']=256*D+2*sum(i*i*y for i,y in b.items())-F(256,44)*(D+2*sum(b.values()))
for j in (3,5,6,8):k['b'+str(j)]=b[j]
r['actual:a']=A125;r['actual:u']=A127;r['Nat5000']=2*sum(a.values())-10000*N+5000*5001*o
A=A125+L[24];G=g+L[20]+A127+ar['G230'];K=L[20]+L[24]+ar['G230']
spec={'countA':(A,1,3917,126),'slopeA':(A+F(7,103)*B,103,457494,75),'costA':(64*A+B,1,260240,105),'countG':(G,1,52,172),'costK':(512*K+B,1,4749,106),'slopeK':(K+F(1,16)*B,16,3148,88)}
for f,(obj,factor,c,nr)in spec.items():
 z=json.loads((p/(f+'.json')).read_text());val=F(z['floor']);seen=set();acc=val*o
 for t,n,coef in z['rows']:
  w=F(coef);assert w and (t,n)not in seen;seen.add((t,n))
  if t=='i':assert w>0;acc+=w*r[n]
  else:assert t=='e';acc+=w*k[n]
 assert len(seen)==nr and len(o)==221 and acc==obj and ceil(factor*val)==c,(f,ceil(factor*val),c)
 print(f,'ceil of scaled price',c,'terms',nr)
assert sum(q[3]for q in spec.values())==672
print('PASS 6 unrestricted rank-38 prices, 672 rational multipliers, no fixed family.')
