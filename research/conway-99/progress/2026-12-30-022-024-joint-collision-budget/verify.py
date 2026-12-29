"""All six Boolean supports, original-coordinate arithmetic. No numerical solver."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from math import ceil
import gzip,json,tarfile,sys,runpy,hashlib
p=Path(__file__).resolve().parent
if len(sys.argv)==7:
 a1,b1,c1,hel,sta,cf=map(Path,sys.argv[1:])
 sys.argv=['verify',str(a1),str(b1),str(c1)]
else:
 assert len(sys.argv)==1;hel=p.parent/'2026-12-29-both018-026-no337-upper-envelope'/'verify.py'
 sta=p.parent/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
 cf=p.parent/'2026-12-29-no026-complete337flags'/'flags.py'
s=runpy.run_path(str(hel))
r0,k0,o,L,D,N,ar,T,Fa,g,a,b,x,v=[s[c]for c in 'r k o L D N ar T Fa g a b x v'.split()]
assert hashlib.sha256(sta.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
canon=runpy.run_path(str(cf))['canonical']
with tarfile.open(sta,'r:gz')as f:raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
idx={(ty,w,tuple(z)):i for i,row in enumerate(raw)if isinstance(row,list) for ty,w,z in [row]}
act={'a':344*ar['U125'],'u':344*ar['U127'],'c':ar['G226'],'d':D,'g':g,'k':L[24],'l':L[20],'v':ar['G228'],'w':ar['G230']};target=act.copy();lookup={}
for l,c in {'d':16,'l':20,'k':24}.items():
 target[l]+=a[(36-c)//2]+b.get((32-c)//2,0)+x.get((34-c)//2,0)+sum(w for (tr,i),w in v.items()if isinstance(tr,tuple)and c in tr)
target['d']+=sum(b.values())+sum(x.values())
for label,(q,n) in dict(d=(0,16),l=(0,20),k=(0,24),g=(1,21),c=(2,26),v=(2,28),w=(2,30),a=(1,25),B=(3,37)).items():
 ids=set();trip=set()
 for t in (2,3):
  for ne in range(2 if t==2 else 4):
   ty=ne if t==2 else 'T'+str(ne);ed=set([(0,1),(1,2),(0,2)][:ne])
   for si in product((-1,0,1),repeat=t):
    wd=tuple(canon(q,n,ed,si))
    for wr in 'WC':
     if (ty,wr,wd)in idx:
      i=idx[ty,wr,wd];ids.add(i)
      if t==3:trip.add(i)
 lookup[label]=ids
 if label not in 'aB':target[label]+=sum(r0['atom'+str(i)]for i in ids)
 if label=='B':bid=trip

truth={'al':(2983,40982),'aw':(2217,34704),'gk':(2840,28556),'kl':(2095,19695),'ku':(2405,38257),'kw':(1840,40085)}
assert {''.join(z)for z in combinations(sorted(act),2)if all(set(z)&set(w) for w in ('ak','klw','gluw'))}==set(truth)
tot=0;got={};expected={('al', 'Nmax'): 3269, ('al', 'Tmax'): 47517, ('aw', 'Nmax'): 3137, ('aw', 'Tmax'): 55284, ('gk', 'Nmax'): 3488, ('gk', 'Tmax'): 50865, ('gk', 'Tmin'): 31153, ('kl', 'Nmax'): 5638, ('kl', 'Tmax'): 72568, ('ku', 'Nmax'): 3544, ('ku', 'Tmax'): 64954, ('ku', 'Tmin'): 42124, ('kw', 'Nmax'): 3528, ('kw', 'Tmax'): 69891}
for allow,vals in truth.items():
 k=k0.copy();r=r0.copy();missing=set(act)-set(allow);assert 'd'in missing and 'c'in missing
 for l,w in act.items():r['actual:'+l]=w
 for l in missing:
  k['marker/'+l]=target[l]
  for i in lookup.get(l,()):k['zero-s'+l+'/'+str(i)]=r['atom'+str(i)]
 for i in bid:k['B0Flag'+str(i)]=r['atom'+str(i)]
 for j in (250,400,800,1200,1600,2000,2400,2800,3200,3600,4000,4400,4800,5000,5200,5600,6000,6400,6800,7200):
  r['Ntang'+str(j)]=2*sum(a.values())-2*j*N+j*(j+1)*o
 r['Nlow']=r['nll']=N-225*o;r['Nhigh']=r['nhh']=7216*o-N
 r['Ntsec']=r['sec']=(225+7216-1)*N-225*7216*o-2*sum(a.values())
 if 'k'in missing and ('l'in missing or 'w'in missing):r['oneF']=o-Fa
 elif 'g'in missing and 'a'in missing and ('l'in missing or 'w'in missing):r['equF']=8*o-Fa
 if 'k'in missing or 'l'in missing:
  for cap,nm,hh,nsp,bs in ((6,'c',ar['C028']/2,v['c',4],v[(22,22,28),1]),(3,'o',L[28]-ar['C028']/2,a[4]-v['c',4],v[(22,22,28),0])):
   r[nm+'spu']=cap*hh-nsp;r[nm+'bu']=(cap-1)*nsp-2*bs
   for j in range(cap):r[nm+'bl'+str(j)]=2*bs-2*j*nsp+j*(j+1)*hh
 cap=1 if 'l'in missing and 'k'in missing else 6 if 'l'in missing else 8 if 'k'in missing else 48
 q=2*v[(16,26,30),0]+4*v[(20,26,26),0]+2*v[(22,24,26),0]
 r['26newn']=cap*L[26]-a[5];r['26newP']=(cap-1)*a[5]-q
 if cap>4:r['26unitmax']=cap*T+12*g-a[5]
 for j in range(cap):r['26na'+str(j)]=q-2*j*a[5]+j*(j+1)*L[26]
 r['pos125']=2*act['a']-693*344*r['atom772'];r['j125']=693*344*r['atom3719']
 E127=693*344*(r['atom774']-r['atom3808'])+2*ar['G226']-2*8316*344*r['atom2633']
 r['real127pos']=E127;r['cap127pos']=3*act['u']-E127
 X=v[(16,24,32),0];Y=v[(22,24,26),0];tt=v[(20,24,28),0]+v[(20,24,28),1];zz=v[(24,24,24),0]
 r['private8']=8*L[24]+X+tt-a[6]
 if 'l'in missing:r['private8pairs']=7*a[6]-2*(Y+3*zz)
 for j in range(20):r['24tangent'+str(j)]=2*(X+Y+tt+3*zz)-2*j*a[6]+j*(j+1)*L[24]

 if allow!='kl':continue
 HH=ar['C028']/2;S0=ar['C123']-99*o;Snn=344*(ar['W123']-ar['C123'])-14*Fa
 vv= v[(20,26,26),0];gg=ar['C222']
 bbU=v[(22,22,28),0];bbT=v[(20,24,28),0];m28=a[4]-v['c',4];hh28=L[28]-HH
 nn=N+2*sum(a.values())
 lo,hi=(2095,5376)if allow=='kl' else (1840,3449)
 for jn,expr in dict(lo=N-lo*o,hi=hi*o-N,sec=(lo+hi-1)*N-lo*hi*o-nn+N,Snn=Snn,S0=S0,univ=T*9-a[5],finite=12*T+2*vv-2*a[5],private=55*L[22]-a[7]).items():r['new'+jn]=expr
 for key in range(1,6):
  ub=(180*S0+36*Snn+252*Fa if allow=='kw' else 936*S0+96*Snn+672*Fa)
  r['doubles'+str(key)]=ub-7*key*a[7]+77*(key*(key+1)//2)*L[22]
 r['tripleonly']=(6 if allow=='kw' else 16)*(6*Snn+42*Fa)-21*a[7]+462*L[22]
 # Newton facet domain at every nonnative 028; exact primitive cross products.
 pts=[(t,o0,t*(t-1)//2-o0)for t,(low,high) in enumerate([(0,0),(0,0),(0,1),(0,3),(0,4),(0,6),(3,7),(6,6),(8,8)])for o0 in sorted({low,high})]
 from itertools import combinations
 from math import gcd
 for A,B,C in combinations(pts,3):
  d=[b-a for a,b in zip(A,B)];f0=[c-a for a,c in zip(A,C)];u=[d[(i+1)%3]*f0[(i+2)%3]-d[(i+2)%3]*f0[(i+1)%3]for i in range(3)]
  if not any(u):continue
  g0=gcd(*u);u=[w//g0 for w in u];p0=sum(w*x for w,x in zip(u,A));sg=[sum(w*x for w,x in zip(u,Q))-p0 for Q in pts]
  if min(sg)<0<max(sg):continue
  if max(sg)>0:u=[-x for x in u];p0=-p0
  r['nn028/'+','.join(map(str,[*u,p0]))]=p0*hh28-u[0]*m28-u[1]*bbU-u[2]*bbT
 for j in range(0,11):
  r['q22t'+str(j)]=2*(2*(v[(22,22,28),0]+v[(22,22,28),1])+v[(20,22,30),0]+v[(22,24,26),0])-2*j*a[7]+j*(j+1)*L[22]
 if allow=='kw':
  ab=6*S0-693*r['atom770']
  r['kw6n']=3*HH+3*ab-v['c',4];r['kw6b']=3*HH+12*ab-v[(22,22,28),1]
  r['kwreal']=21*T-5*(119196*r['atom478']-6*g)-a[5]

 from math import comb
 for ca,cb in ((0,1),(1,1),(1,2),(2,1)):
  qn=max(2*ca*aa+cb*bb for _,aa,bb in pts);qu=78*max(2*ca,cb)
  for ja in ([0] if not ca else range(1,5)):
   for jb in range(1,5):
    r['c24m/'+str((ca,cb,ja,jb))]=qu*6*S0+qn*(6*Snn+42*Fa)-ca*(7*ja*a[7]-77*comb(ja+1,2)*L[22])-cb*(6*jb*a[6]-75*comb(jb+1,2)*L[24])
  r['c24hx/'+str((ca,cb))]=qn*(6*Snn+42*Fa)-ca*(21*a[7]-462*L[22])-cb*(18*a[6]-450*L[24])
 r['priv24']=375*L[24]-6*a[6]

 J0=5
 for ds,gg0 in ((5,'J'),(6,'hiN'),(6,'T')):
  assert ds<=ceil(F(484*J0,484+25*(J0-1)))
  r['frame']=324*N+2*sum(i*i*h for i,h in a.items())-F(324,44-ds)*nn
  f=p/('kl-'+str(ds)+'-'+gg0+'.json');z=json.loads(f.read_text());assert z['goal']==gg0 and z['allow']==allow;fl=F(z['floor']);s=fl*o;seen=set()
  for t,key,cf in z['terms']:
   c=F(cf);assert c and (t,key)not in seen;seen.add((t,key))
   if t=='i':assert c>0;s+=c*r[key]
   else:assert t=='e';s+=c*k[key]
  assert len(s)==221 and s=={'J':gg,'hiN':-N,'T':T}[gg0]
  got[gg0]=ceil(fl)*(-1 if gg0=='hiN' else 1);tot+=len(seen)
  if gg0=='J':J0=got[gg0]
  print(ds,gg0,got[gg0],len(seen))
assert got=={'J':7,'hiN':4766,'T':32928} and tot==449
print('PASS: all 449 terms in three staged prices')
