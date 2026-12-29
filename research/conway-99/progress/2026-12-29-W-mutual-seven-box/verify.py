from fractions import Fraction as F
from pathlib import Path
from math import comb
import base64,hashlib,runpy,sys,json
P=Path(__file__).resolve().parent
if len(sys.argv) in (5,6):
 az,bp,st,station=map(Path,sys.argv[1:5]);data=az.read_bytes()
else:
 assert len(sys.argv)==1
 up=P.parent;station=up/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 bp=up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py';st=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sc=st.read_bytes();assert hashlib.sha1(b'blob '+str(len(sc)).encode()+b'\0'+sc).hexdigest() in {'774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30'}
f=runpy.run_path(str(st));base=bp.read_bytes();R,K,z,o=f['cone'](data,base,'T');_,_,ar,D,N,a,b,x,v,L,_=f['replay'](data,base,None)
g=z['g'];K['noSix']=b[6];K['zerobig']=z['B'];R['b3true']=z['T']-b[3]
R['split016-10']=10*D-a[10];R['D148sq']=148*D-D-2*sum(b.values());R['doubleReal']=2772*o-8*D-g
C=2*b[0]+b[1]+5*b[2]+4*b[4]
for t in range(1,19):R['do'+str(t)]=t*(t+1)*(2772*o-g)-128*t*D+4*C
E=693*(344*R['atom769']-343*R['atom770']);FA=ar['G014']/2
C1=2*b[0]+b[1]+b[2]+4*b[4]+2*E+9*FA
for t in range(1,19):R['ded'+str(t)]=t*(t+1)*(2772*o-g)-128*t*D+4*C1

import gzip
raw=gzip.decompress(base64.b64decode(b''.join(q.read_bytes() for q in sorted(P.glob('prices.b64.*')))))
assert hashlib.sha256(raw).hexdigest()=='913f9e0effa7a353e823629b38bf4303f60668f325404eeb0a11835d6730e60f'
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

forms=(P/'forms.txt').read_bytes()
assert hashlib.sha256(forms).hexdigest()=='d640961d2a72a087fd4564006f636a0e93fee7a7451c5681828dac4dc8db9020'
fs={tuple(map(int,q.split()))for q in forms.splitlines()}
assert len(fs)==103
del K['zerobig']
U=v[(22,22,28),1];H=ar['C028']/2;z0=sum(i*v[(16,28,28),i]for i in range(3));z1=sum((2-i)*v[(16,28,28),i]for i in range(3));S=ar['C123']-99*o
Q16=256*D+2*sum(i*i*y for i,y in b.items())-F(256,44)*(D+2*sum(b.values()))
Cmix=sum((i*i-F(288,44))*y for i,y in x.items())

def bad(n):
 k,r=divmod(n,7);return 7*comb(k,2)+k*r
def tariff(hi):
 def value(d):
  n=max(i for i in range(8+d)if bad(i)<=d)
  return min(comb(n,2)-d,21+6*d+comb(d,2))
 return max(value(d)for d in range(hi+1)),max(F(value(d)-21,d)for d in range(1,hi+1))
KM=(1,1,3,6,8,11,15,19,24,24,24)
@lru_cache(None)
def isgood(hi,al,be,ga):
 assert be>=0 and ga>=0
 for k,t in enumerate(KM,4):
  for m in range(1,min(hi,t)+1):
   if k>4*m:continue
   h,r=divmod(4*m,k);assert k>=al*m-be*comb(m,2)-ga*(k*comb(h,2)+h*r)
 return True
Vbase=4*b[0]+3*b[1]+2*b[2]+4*b[4];Pbase=2*b[0]+b[1]+b[2]+4*b[4]
Vs=(Vbase+4*b[2],Vbase+2*E+12*FA);Ps=(Pbase+4*b[2],Pbase+2*E+9*FA)
Bcap=(4*D,F(4,9)*(D+2*sum(b.values())))

M16=sum(tr.count(16)*y for (tr,jj),y in v.items() if isinstance(tr,tuple))
Z0=v[(16,28,28),0];Z2=v[(16,28,28),2]
K['splitMatched18']=v['cx',8]-2*v['c',10]
R['ordinarySplitPairs10']=9*a[10]-2*M16
A125=344*ar['U125'];E125=693*344*R['atom772']
R['125reflectHb']=693*344*R['atom3719']+8316*344*R['atom3095']-32*D-2*(E125-A125)
from math import comb
INF=1000000
def table(aMax=7,delta=5):
 t=[[INF]*45 for i in range(aMax+1)];t[0][0]=0
 for a in range(1,aMax+1):
  t[a][0]=0
  for n in range(1,45):
   if n<=a:t[a][n]=0;continue
   weights=[(k,t[a-1][n-1-k]+k*k)for k in range(min(delta,n-1,a)+1)if t[a-1][n-1-k]<INF]
   if not weights:continue
   dp={0:0}
   for _ in range(n):
    nxt={}
    for s,v in dp.items():
     for k,w in weights:
      if v+w<nxt.get(s+k,INF):nxt[s+k]=v+w
    dp=nxt
   poss=[v//2 for v,b in dp.items()if v%2==0 and b<=n*v//2];t[a][n]=min(poss,default=INF)
 A=[]
 for n in range(45):
  low=min(t[7-i][n-3*i]+3*i for i in range(min(n//3,7)+1))
  if low<INF:A.append((n,low))
 return t,A

rt,ATL=table()
flagfile=Path(sys.argv[5]) if len(sys.argv)==6 else P.parent/'2026-12-29-no026-complete337flags'/'flags.py'
ft=runpy.run_path(str(flagfile))['charts'](station)
theta=(39*z['B']-238392*R['atom3957'])/3
for i,(nn,aa,bb) in ft.items():K['phys337/'+str(i)]=nn*R['atom'+str(i)]-aa*z['B']-bb*theta
R['Theta337low']=theta;R['Theta337cap']=7*z['B']-theta
R['Fano10']=10*o-FA
H125=8316*344*R['atom3095'];J125=693*344*R['atom3719']
R['j125bad2']=J125-2*H125+16*D;R['125h1']=A125+E125-H125+16*D
R['125h2']=2*A125-H125+16*D
R['hbad14']=693*344*R['atom3719']-2*8316*344*R['atom3095']+10*D-2*(E125-A125)
R['hbad12']=J125-2*H125+4*D-2*(E125-A125)
R["125reflect"]=J125-2*H125+16*D-2*(E125-A125)  # prior reflection row; also follows from hbad12 + 12D
R['pos125cap']=2*A125-E125;R['j125bad']=J125-16*D;R['125zero']=12*A125-5*E125-H125+16*D;R['125upperj']=3*A125+E125-J125+32*D
R.update({'realU127':344*ar['U127'],'global3mark':2*N+z['B']-4523*o,'global4neut':2*D+2*N+2*L[20]-192*o,'global18lw':2*N+2*L[20]+ar['G230']-3105*o,'global18121127':2*N+g+344*ar['U127']-6974*o,'global18127':2*N+344*ar['U127']-172*o})
targets={'d':D,'l':L[20],'k':L[24],'g':g,'a':344*ar['U125'],'u':344*ar['U127'],'c':ar['G226'],'v':ar['G228'],'w':ar['G230']}
actual=dict(targets,n=N)
for letter,q in [('l',20),('k',24),('d',16)]:
 targets[letter]+=a[(36-q)//2]+b.get((32-q)//2,0)+x.get((34-q)//2,0)+sum(zz for (tr,i),zz in v.items()if isinstance(tr,tuple)and q in tr)
targets['d']+=sum(b.values())+sum(x.values())
targets['g']+=a[5]+b[3]+x[4]+sum(zz for (tr,i),zz in v.items()if isinstance(tr,tuple)and 26 in tr)

R['dispF']=4*o-ar['G014']
E127=693*344*(R['atom774']-R['atom3808'])+2*ar['G226']-2*8316*344*R['atom2633']
R['edge127lo']=E127;R['edge127hi']=3*344*ar['U127']-E127
# Complete requested pair/triple rows of the named empty cost/charge shells.
import tarfile,itertools
flpath=Path(sys.argv[5]) if len(sys.argv)==6 else P.parent/'2026-12-29-no026-complete337flags'/'flags.py'
canonical=runpy.run_path(str(flpath))['canonical']
with tarfile.open(station,'r:gz')as ff:atlas=json.loads(gzip.decompress(ff.extractfile('./shells.json.gz').read()))['raw']
ids={(a1,b1,tuple(wd)):i for i,r0 in enumerate(atlas) if isinstance(r0,list)for a1,b1,wd in [r0]}
for letter,(q0,n0) in dict(d=(0,16),l=(0,20),k=(0,24),g=(1,21),c=(2,26),v=(2,28),w=(2,30)).items():
 summands=set()
 for k0 in (2,3):
  for ne in range(2 if k0==2 else 4):
   typ=ne if k0==2 else 'T'+str(ne)
   E0=set(((0,1),(1,2),(0,2))[:ne])
   for zz in itertools.product((-1,0,1),repeat=k0):
    ww=tuple(canonical(q0,n0,E0,zz))
    for wr in 'WC':
     key=(typ,wr,ww)
     if key in ids:summands.add(ids[key])
 targets[letter]+=sum(R['atom'+str(i)]for i in summands)

ledger=runpy.run_path(str(P/'finite.py'))['ledger']()
from itertools import product
# labels 7,8 separate identical and antipodal finite vectors from distinct vectors of the same product.
V=[w for w in product(range(7),repeat=6) if sum(i*i for i in w)%7==4];anchor018=(2,0,0,0,0,0)
def neg(z):return tuple((-i)%7 for i in z)
def lab(z,w):return 7 if z==w else 8 if z==neg(w) else sum(i*j for i,j in zip(z,w))%7
LX=[lab(anchor018,w) for w in V];reps=[V[LX.index(i)] for i in range(9)];Phi=[]
for degree,w in enumerate([(171,171,-238,-33,-33,-238,171,10000,10000),(0,-283,0,-200,200,0,283,10000,-10000)]):
 assert all(w[-i%7]==(-1)**degree*w[i] for i in range(7)) and w[8]==(-1)**degree*w[7]
 p=[sum(w[k]*w[lab(y,z)] for k,z in zip(LX,V)) for y in reps];assert len(V)==16856 and p[7]>0
 co=lambda i,j:(i if degree else 1)*F(p[j],p[7]);row=N*co(18,7)+sum(2*co(i,i%7)*t for i,t in a.items())
 for i in (3,4,10):row+=2*(co(i,7 if i%7==4 else 8)-co(i,i%7))*v['c',i]
 Phi.append(row)
runpy.run_path(str(P/'seven.py'))['run']()
cuts={'cdgklv_mu': 18828, 'cdgklv_six': 94741}
cells=set();terms=0;bounds={};JE=[(0,0),(1,1),(2,2),(3,5),(6,42)]

for cert in json.loads(raw):
 lo,hi,cap,ja,jb,mo=(cert[k] for k in ('lo','hi','cap','jmin','jmax','mo'))
 kind=cert['kind'];assert kind in cuts;sl,goal=kind.split('_')
 assert (lo,hi,ja,jb,mo)==(0,12,0,42,1)
 assert cap==(128 if sl=='empty' else 0)
 originalcap=cap;cap=0
 r=dict(R);k=dict(K);h=min(lo,7)
 if sl!='empty':k['conditionalZero']=sum(targets[letter]for letter in sl)
 if cap<0:r['minL/'+str(-cap)]=L[20]+cap*o
 if sl=='empty':r['Ncap']=128*o-N;r['Ncapaux']=127*N-2*sum(a.values())
 if cap>0:
  r['orth20']=F(5*cap,12)*L[20]-v[((20,20,32),0)]
  r['Lcap']=cap*o-L[20];r['global020frame']=45*cap*L[20]+a[8]-110*v[(20,20,32),0]
 r['edgeUnion']=(2772-2*(32*h-5*comb(h,2)))*o-g
 if lo==hi:k['dEq']=D-lo*o;k['bEq']=sum(b.values())-comb(lo,2)*o;k['mixedMass']=sum(x.values())-lo*N
 else:r['dLo']=D-lo*o;r['dHigh']=hi*o-D;r['secantD']=(lo+hi-1)*D-lo*hi*o-2*sum(b.values());r['mixedlo']=sum(x.values())-lo*N;r['mixedhi']=hi*N-sum(x.values())
 if ja==jb:k['Jfixed']=J-ja*o
 else:r['Jlo']=J-ja*o;r['Jup']=jb*o-J
 r['028nativeHi']=21*H+F(hi+11,2)*z0-T0-U
 r['trXtrue']=W; ht,sl=tariff(hi);r['t28nat']=21*H+sl*z0-T0-U
 val=F(cert['value']);acc=0*o;ids=set()
 for ty,key,wt in cert['rows']:
  w=F(wt);assert w and (ty,key)not in ids;ids.add((ty,key))
  if ty=='e':assert key!='zerobig';acc+=w*k[key];continue
  assert ty=='i' and w>0
  if key=='W7qS':
   assert cert['kind'].startswith('cdgklv_')
   for m in range(17):
    for h in range(min(10,m)+1):
     d=max(0,h-7);b0=m-h
     assert comb(m,2)<=3*m+5*d+12*b0
   row=3*a[7]+10*v[(22,22,28),1]+1512*ar['G014']/2-2*(v[(22,22,28),0]+v[(22,22,28),1])
  elif key=='W2071':
   row=(2024+2071)*N-2024*2071*o-N-2*sum(a.values())
  elif key=='qword7':
   assert cert['kind'].startswith('cdgklv_');row=7*L[22]+2*v[(22,22,28),1]+126*ar['G014']/2-a[7]
  elif key in ('wunit3','wdark','wunitP','wtotalP'):
   assert cert['kind'].startswith('cdgklv_')
   # A true 028, including a nonunit, receives at most 3 real splits. Binom(j,2)<=j<=3.
   row={'wunit3':3*H-v['c',4], 'wdark':3*H-v[(22,22,28),1], 'wunitP':v['c',4]-v[(22,22,28),1], 'wtotalP':a[4]-v[(22,22,28),1]-v[(22,22,28),0]}[key]
  elif key.startswith('unitplus/'):
   ia,ib,ic=map(int,key.split('/')[1].split(','));assert cert['kind'].startswith('cdgkvw_');assert all(ia+ib*j+ic*comb(j,2)>=0 for j in range(4));row=ia*H+ib*v['c',4]+ic*v[(22,22,28),1]
  elif key=='n127return':assert cert['kind'].startswith('cdgkvw_');row=8316*344*R['atom2705']-3*693*344*R['atom774']+8*344*ar['U127']
  elif key.startswith('flux/'):
   d=int(key.split('/')[1]);assert d in (0,1);row=Phi[d]
  elif key.startswith('ntan/'):
   j=int(key.split('/')[1]);row=N+2*sum(a.values())+j*j*o-2*j*N
  elif key=='nsec/replay':
   il,ih=(2024,2459) if cert['kind'].startswith('cdgklv_') else (2369,3010);row=(il+ih)*N-il*ih*o-(N+2*sum(a.values()))
  elif key.startswith('quot28/'):
   ii,ax,bx,cx=map(int,key.split('/')[1].split(','));assert ii in (0,1)
   m=(6,3)[ii];assert all(ax+bx*j+cx*comb(j,2)>=0 for j in range(m+1))
   assert cert['kind'].split('_')[0] in ('cdgklv','cdgkvw')
   row=ax*(H,L[28]-H)[ii]+bx*(v['c',4],a[4]-v['c',4])[ii]+cx*(v[(22,22,28),1],v[(22,22,28),0])[ii]
  elif key.startswith('root22finite/'):
   assert cert['kind'].startswith('cdgklv_')
   co=tuple(map(int,key.split('/')[1].split(',')));assert len(co)==4
   assert all(sum(x*y for x,y in zip(co,(n,d,c,1)))>=0 for n,d,c in ledger)
   U0=v[((22,22,28),1)];U1=v[((22,22,28),0)];row=sum(x*y for x,y in zip(co,(a[7],2*U0,2*(U0+U1),L[22])))
  elif key.startswith('mot/'):
   _,m,t=key.split('/',2);m=int(m);t=F(t);assert 1<=m<=ja and t>0
   trmin,varmax=metrics(m);row=98*G+t*W+(varmax/t)*o-F(9,11)*trmin*N
  elif key.startswith('z1class/'):
   alpha,*c=map(int,key.split('/')[1].split(','));assert alpha==5 and len(c)==6
   for m in range(11):
    for ti in range(min(alpha,m-2*max(m-9,0))+1):
     if alpha==ti and m!=ti:continue
     qh,re=divmod(m-ti,alpha-ti) if alpha>ti else (0,0)
     ub=qh*comb(alpha-ti,2)+comb(re,2)
     for val1 in (0,ub):assert sum(y0*y1 for y0,y1 in zip(c,(m,ti,comb(m,2),comb(ti,2),val1,1)))>=0
   row=sum(y0*y1 for y0,y1 in zip(c,(a[10],v['c',10],M16,Z2,v[(16,28,28),1],D)))
  elif key.startswith(('o6geo/','halfW/')):
   g6=key.startswith('o6geo/')
   nums=list(map(int,key.split('/')[1].split(',')))
   if g6:kind,ii=nums[:2];c=nums[2:];assert kind in (0,1) and ii==(kind if c[-2]>=0 else 2)
   else:ii=nums[0];c=nums[1:];assert ii==(1 if c[-2]>=0 else 0)
   assert len(c)==6
   for m in range(11):
    rep=max(0,m-9)
    for ti in range(m-2*rep+1):
     if g6 and (ti>6 or (ti==6 and ti!=m)):continue
     low=rep
     if g6 and not kind:
      n=m-ti
      q,re=divmod(n,6-ti) if ti<6 else (0,0)
      low=(6-ti)*comb(q,2)+q*re
     for p in (low,comb(m-ti,2)):
      assert sum(a0*a1 for a0,a1 in zip(c,(m,ti,comb(m,2),comb(ti,2),p,1)))>=0
   wb=sum(y for (tr,jj),y in v.items() if tr==(16,20,36))
   vv=([M16-Z0-Z2-v[(16,28,28),1],wb,M16-Z0-Z2] if g6 else [M16-Z0-Z2,wb])[ii]
   row=sum(q0*q1 for q0,q1 in zip(c,(a[10],v['c',10],M16,Z2,vv,D)))
  elif key.startswith('RamSplit/'):
   ii,c1,c2,c3,c4=map(int,key.split('/')[1].split(','));assert ii in (0,1)
   for n,dlo in ATL:
    dhi=min(hi,comb(n,2),5*n//2)
    if dlo<=dhi:assert all(c1*n+c2*d+c3*comb(n,2)+c4>=0 for d in (dlo,dhi))
   nq=[H,L[28]-H][ii];mass=[v['c',4],a[4]-v['c',4]][ii];nd=[z0,z1][ii]
   pp=[T0+U+z0,T1+v[(22,22,28),0]+z1][ii]
   row=c1*mass+c2*nd+c3*pp+c4*nq
  elif key.startswith('splithull/'):
   c=tuple(map(int,key.split('/')[1].split(',')));assert len(c)==6
   for m in range(11):
    for ti in range(m+1):
     for p in (0,comb(m-ti,2)):
      assert sum(ii*jj for ii,jj in zip(c,(m,ti,comb(m,2),comb(ti,2),p,1)))>=0
   row=sum(ii*jj for ii,jj in zip(c,(a[10],v['c',10],M16,Z2,M16-Z0-Z2,D)))
  elif key.startswith('028boxcensus/'):
   ii,t=map(int,key.split('/')[1].split(','));assert ii in (0,1) and t>=0
   nq=[H,L[28]-H][ii];mass=[v['c',4],a[4]-v['c',4]][ii]
   pp=[T0+U+z0,T1+v[(22,22,28),0]+z1][ii]
   row=2*pp-2*t*mass+t*(t+1)*nq
  elif key.startswith('038tan/'):
   t=F(key.split('/',1)[1]);assert t>0;row=38*t*t*L[22]+a[7]+4*U-2*t*(a[7]-v[(16,22,34),0]-v[(22,24,26),0])
  elif key.startswith('MMnew/'):
   t=F(key.split('/',1)[1]);row=Q16+2*t*Cmix+t*t*W
  elif key.startswith('witt/'):
   c,z_,t,b_,m=map(int,key.split('/')[1].split(','));assert (c,z_,t,b_,0,0,0,m)in fs
   row=z_*T0+t*T1+3*b_*v[(24,24,24),0]+m*L[24]-c*(a[6]-X)
  elif key.startswith('starjoin/'):
   al,be,i=key[len('starjoin/'):].split(',');al,be=F(al),F(be);i=int(i)
   assert i in (0,1) and isgood(hi,al,be,F(0));row=2772*o-g-16*al*D+be*Vs[i]
  elif key.startswith('starcombined/'):
   al,be,ga,i,j=key[len('starcombined/'):].split(',');al,be,ga=F(al),F(be),F(ga);i,j=int(i),int(j)
   assert i in (0,1) and j in (0,1) and isgood(hi,al,be,ga);row=2772*o-g-16*al*D+be*Vs[i]+2*ga*Ps[j]
  elif key.startswith('turx/'):
   cc,zz,t,bb,u,jj,ww,m,i0,i2=map(int,key.split('/')[1].split(','));assert jj==0 and i0 in (0,1)and i2 in (0,1)and (cc,zz,t,bb,u,jj,ww,m)in fs
   hh=(6*S*ht,126*S+2*sl*z0)[i0];aa=((E+21*FA)*ht,21*(E+21*FA)+sl*(z0+z1))[i2]
   row=zz*T0+t*T1+3*bb*v[(24,24,24),0]+u*hh+ww*aa+m*L[24]-cc*(a[6]-X)
  elif key.startswith('bePair/'):
   i,t=map(int,key.split('/')[1].split(','));assert i in (0,1)and 1<=t<=18
   row=t*(t+1)*(2772*o-g)-128*t*D+4*(Pbase+4*Bcap[i]+9*FA)
  elif key.startswith(('beV/','bejoin/')):
   pre,data=key.split('/',1);q=data.split(',');i=int(q[-1]);al,be=map(F,q[:2]);ga=F(q[2])if pre=='bejoin'else F(0)
   assert i in (0,1) and isgood(hi,al,be,ga)
   row=2772*o-g-16*al*D+be*(Vbase+4*Bcap[i]+12*FA)+2*ga*(Pbase+4*Bcap[i]+9*FA)
  elif key.startswith('extra/'):
   c,z_,t,b_,u,jj,ww,m,i0,i2=map(int,key.split('/')[1].split(','));assert jj==0 and i0 in (0,1) and i2 in (0,1) and (c,z_,t,b_,u,jj,ww,m)in fs
   hh=[6*S*comb(hi+7,2),126*S+(hi+13)*z0][i0]
   aa=[(E+21*FA)*comb(hi+7,2),21*(E+21*FA)+F(hi+13,2)*(z0+z1)][i2]
   row=z_*T0+t*T1+3*b_*v[(24,24,24),0]+u*hh+ww*aa+m*L[24]-c*(a[6]-X)
  else:row=r[key]
  acc+=w*row
 kind=cert['kind'];Dse=a[7]-2*v[(22,22,28),1]-126*ar['G014']/2
 target={'mu':21*(Dse-6*L[22])-v[(22,22,28),0],'six':27*Dse-147*L[22]-2*v[(22,22,28),0]}[goal]
 assert len(o)==221 and acc==target-val*o
 key=kind+str(cap);cv={(key,d,j) for d in range(lo,hi+1)for j in range(ja,jb+1)}
 assert not cells&cv;cells|=cv;terms+=len(ids);bounds.setdefault(kind,[]).append((lo,hi,ja,jb,originalcap,val))
 print('PASS',kind, 'D',lo,hi,'J',ja,jb,'option',originalcap, 'lower:',val,len(ids))
assert set(bounds)==set(cuts)
for s,m in cuts.items():
 assert len(bounds[s])==1
 lo,hi,ja,jb,scope,val=bounds[s][0]
 assert -((-val.numerator)//val.denominator)>=m
 print('CERTIFIED',s,m)
print('PASS',len(cells),'objective-cells',terms,'nonzero multipliers',len(bounds),'prices')
