"""Exact proof; standard library only."""
from pathlib import Path
from math import ceil,comb
from fractions import Fraction as F
import hashlib,base64,gzip,json,runpy,sys
p=Path(__file__).resolve().parent
if len(sys.argv)==4:
 data=Path(sys.argv[1]).read_bytes();b=Path(sys.argv[2]).read_bytes();s=Path(sys.argv[3])
else:
 assert len(sys.argv)==1;up=p.parent
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 b=(up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py').read_bytes()
 s=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sb=s.read_bytes()
assert hashlib.sha1(b'blob '+str(len(sb)).encode()+b'\0'+sb).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
r,k,ar,D,N,a,b,x,v,L,o=runpy.run_path(str(s))['replay'](data,b,None)
B=ar['G337'];g=ar['G121'];T=L[26]-4*g;Fa=ar['G014']/2;E=119196*r['atom478']-6*g
k['B0']=B;r['FM']=ar['G222']-2*Fa;r['highF']=54*o-Fa;r['Dceil']=141*o-D
r['active']=2772*o-g-8*D;k['b3']=b[3];k['b6']=b[6]
r['a10']=12*D-a[10];r['M16']=11*a[10]-2*sum(tr.count(16)*w for (tr,j),w in v.items() if isinstance(tr,tuple))
R=v[(16,26,30),0];V=v[(20,26,26),0];Y=v[(22,24,26),0];K=2*R+4*V+2*Y
r['EcapUnit']=12*g+48*T-a[5];r['EextraV']=9*g+48*T+V-a[5];r['allunitboxes']=1128*T-Y-V
r['Knon']=3*a[5]+44*48*T-K;r['Kred']=2*a[5]+4*V+45*48*T-K
for j in (1,2,3):r['26tangent'+str(j)]=K-2*j*a[5]+(j*(j+1)*3)*g+(2*j*48)*T
T0=v[(20,24,28),1];T1=v[(20,24,28),0];U0=v[(22,22,28),1];Z0=sum(j*v[(16,28,28),j]for j in range(3));H0=ar['C028']/2;H1=L[28]-H0;Z1=sum((2-j)*v[(16,28,28),j]for j in range(3));c4=v['c',4]
r['025']=25*H0-c4;r['125']=25*H1-(a[4]-c4);r['H0']=21*H0+9*Z0-T0-U0;r['H1']=15*H1+9*Z1-T1
for j in range(1,7):r['Fano26/'+str(j)]=T-j*Fa+10*comb(j+1,2)*o
r['E.positive']=E;r['efloor']=E;r['ecap']=4*T-E;r['secD']=140*D-2*sum(b.values())
r['loT']=T-o;r['loN']=N-o;r['mixceil']=141*N-sum(x.values());r['mixfloor']=sum(x.values())
S125=344*ar['U125'];HE=693*344*r['atom772'];HH=8316*344*r['atom3095'];JJ=693*344*r['atom3719']
for j,row in enumerate([JJ-2*HH+16*D,S125+HE-HH+16*D,JJ-2*HH+10*D-2*(HE-S125),2*S125-HH+16*D]):r['actual125/'+str(j)]=row
# At B=0 all true026 wedges vanish and all positive-or-negative-shore edges have opposite cap.
k['W0']=2860704*r['atom2813'];k['Ecap']=238392*r['atom3654']-9*g-2*E

ids=[(-2,-1,617),(-2,0,645),(-2,1,539),(-2,2,540),(-1,-1,646),(-1,0,574),(-1,1,577),(-1,2,579),(0,0,475),(0,1,476),(0,2,477),(1,1,478)]
G=344*sum((1+(i!=j))*r['atom'+str(h)] for i,j,h in ids)-16*g-2*B
r['tariffA']=9*G-54*g-8*E;r['tariffB']=3*G-18*g-3*E+T;r['T33']=T-33*o
r['rank44']=256*D+2*sum(i*i*z for i,z in b.items())-F(256,44)*(D+2*sum(b.values()))
r['Dfloor']=D;r['hiD']=141*o-D;r['G127F']=ar['G127']-2*Fa+56*o
k['b5']=b[5];k['b8']=b[8]
results={};nn=0
for ff in sorted(p.glob('price-*.json')):
 z=json.loads(ff.read_text());nm,tm=map(int,ff.stem.removeprefix('price-').split('_'));assert (nm,tm)==(z['B'],z['T'])
 fl=F(z['value']);ans=fl*o;seen=set()
 for t,ky,w in z['rows']:
  w=F(w);assert w and (t,ky)not in seen;seen.add((t,ky))
  if t=='i':assert w>0;ans+=w*r[ky]
  else:assert t=='e';ans+=w*k[ky]
 assert ans==nm*N+tm*T and len(ans)==221;results[nm,tm]=ceil(fl);nn+=len(seen)
print('planes:',sorted(results.items()),'terms',nn)
expected={(-32,-1):-258677,(-24,-1):-203837,(-16,-1):-149972,(-12,-1):-128369,(-8,-1):-114356,(-4,-1):-106033,(-1,-1):-101914,(-1,0):-7216,(0,-1):-100659,(3,-1):-97196,(6,-1):-94808,(10,-1):-93124,(30,1):84362,(31,1):85186,(33,1):86618}
assert results==expected and nn==1937
cuts={};nt=0
for ff in sorted(p.glob('cut-*.json')):
 nl,nm,tm=map(int,ff.stem.removeprefix('cut-').split('_'));assert (nm,tm)==(0,-1)and nl in(5000,6000)
 uc=7216;rr=dict(r);rr.update(Nsec=(uc+nl-1)*N-nl*uc*o-2*sum(a.values()),Nlow=N-nl*o,Nhyp=uc*o-N)
 z=json.loads(ff.read_text());assert(nm,tm)==(z['B'],z['T']);fl=F(z['value']);ans=fl*o;seen=set()
 for t,ky,w in z['rows']:
  w=F(w);assert w and (t,ky)not in seen;seen.add((t,ky))
  if t=='i':assert w>0;ans+=w*rr[ky]
  else:assert t=='e';ans+=w*k[ky]
 assert ans==-T;nt+=len(seen);cuts[nl]=-ceil(fl)
assert cuts=={5000:66999,6000:53048}
print('conditional upper T:',cuts,'terms',nt)
planes={1:3298,16:52207,32:86011,40:90483,56:99192,64:102602,100:115129}
planes.update({m:q for (m,j),q in results.items() if j==1})
def tranche(n):
 lo=max([33,77112 if n<=400 else 0,41337 if n<=1500 else 0]+[q-m*n for m,q in planes.items()])
 hi=min([v for nn,v in cuts.items()if nn<=n]+[m*n-q for (m,j),q in results.items()if j==-1])
 return lo,hi
s=8*1216214268489596303;delta=340974683616623505126549;den=2*15269424625000000000000
def axes2(t):return max(0,-(-(s*t*t-delta*t)//den))
def bound(n):
 lo,hi=tranche(n)
 return (comb(n,2)+axes2(lo),n,lo,hi) if lo<=hi else (10**20,n,lo,hi)
print('two-shelf minimum',min(map(bound,range(225,7217))))
assert nn==1937 and nt==309 and min(map(bound,range(225,7217)))==(806494,825,59612,99671)
