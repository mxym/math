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
count=0;results={}
for f in sorted(p.glob('p-*.json')):
 name,ah,dl,dh,nl,nh,i,j=f.stem.split('-') if '--' not in f.stem else (None,None,None,None,None,None,None,None)
 if name is None: # the conditional upper objective is (-1,0).
  import re
  ah,dl,dh,nl,nh,i,j=map(int,re.fullmatch(r'p-(\d+)-(\d+)-(\d+)-(\d+)-(\d+)-(-?\d+)-(-?\d+)',f.stem).groups())
 else:ah,dl,dh,nl,nh,i,j=map(int,(ah,dl,dh,nl,nh,i,j))
 assert (dl,dh,nl)==(0,141,0);z=json.loads(f.read_text());assert(i,j)==(z['B'],z['T']);rr=dict(r)
 if ah:
  rr['Tcut']=ah*o-T
  for tag,c in [('binom',F(ah-1,2)),('turan',F(2*ah,5))]:rr['A10t'+tag]=10*D+3*c*T-a[10]
  Xp=v[(16,24,32),0]+Y+4*(ah-1)*T
  for c,w,t,m in [(1,0,0,20),(4,2,1,30),(9,3,1,90),(9,9,4,45),(15,12,5,90),(5,4,0,60)]:rr['pay24'+str((c,w,t,m))]=w*T0+t*T1+m*L[24]-c*(a[6]-Xp)
  rr['Fmax']=max(n for n in range(55)if all(ah>=j*n-10*comb(j+1,2)for j in range(1,7)))*o-Fa
 if nh:
  rr['Nsec']=(nh-1)*N-2*sum(a.values());rr['Nlow']=N;rr['Nhyp']=nh*o-N
 q=F(z['value']);total=q*o;seen=set()
 for t,key,w in z['rows']:
  w=F(w);assert(t,key)not in seen and w;seen.add((t,key))
  if t=='i':assert w>0;total+=w*rr[key]
  else:assert t=='e';total+=w*k[key]
 assert len(total)==221 and total==i*N+j*T
 count+=len(seen);results[ah,nh,i,j]=ceil(q);print((ah,nh),'objective',(i,j),'rounds to',ceil(q),'terms',len(seen))
assert list(sorted((i,j,q)for (ah,nh,i,j),q in results.items()if not ah and not nh))==[(1,0,225),(1,1,3298),(16,1,52207),(32,1,86011),(40,1,90483),(56,1,99192),(64,1,102602),(100,1,115129)]
print('PASS',len(results),'prices;',count,'nonzero rational terms, all 221 coordinates.')
assert {z:v for z,v in results.items() if z[0] or z[1]}=={(10,0,-1,0):-5995,(10,0,1,0):3431,(0,400,0,1):77112,(0,1500,0,1):41337}
assert len(results)==12 and count==1121
# "whole", not abs18, in the published two-pool spectral certificate.
s=8*1216214268489596303;delta=340974683616623505126549;den=2*15269424625000000000000
def H(t):return max(0,-(-(s*t*t-delta*t)//den))
def candidate(t):
 n=max([225,3431 if t<=10 else 0,401 if t<77112 else 0,1501 if t<41337 else 0]+[-((t-q)//i) for (ah,nh,i,j),q in results.items() if not ah and not nh and j==1])
 return (n*(n-1)//2+H(t),n,t)
best=min(map(candidate,range(1,120001)))
assert best==(806124,845,58971) and H(120000)>best[0] and (2*120000+1)*s>delta
print('two disjoint physical long-axis shelves:',best)
