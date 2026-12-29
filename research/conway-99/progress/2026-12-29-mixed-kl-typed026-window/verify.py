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
tot=0;got={};expected={('kl','Tmin'):23346,('kl','Nmax'):5376}
for allow,vals in truth.items():
 if allow!="kl":continue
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
 # 0513bea4: minimum actual V pairs at each physical owner under the pure-026 and no337 hypotheses.
 eta=[[0,0,0,0,0,0,0,0,0,24],[0,0,0,0,0,0,0,0,4],[0,0,0,0,0,0,0,0,13],[0]*7,[0]*2]
 from math import comb
 E=119196*r['atom478']-6*g;V=v[(20,26,26),0]
 Y=v[(22,24,26),0]
 for co in [(144,-36,268,-83,18),(12,-3,7,-3,8),(112,-28,35,-15,14)]:
  F0=(T,E,a[5],Y+2*V,2*V);seen=0
  for e,table in enumerate(eta):
   for n,lb in enumerate(table):
    for c0 in range(max(lb,n-6),comb(n,2)+1-(n==9)):
     assert sum(x*y for x,y in zip(co,(1,e,n,comb(n,2),c0)))>=0
     seen+=1
  r['q26hull/'+','.join(map(str,co))]=sum((u*w for u,w in zip(co,F0)),0*o)
  print('priced all',seen,'literal tables:',co)
 for f in sorted(p.glob('z-'+allow+'-*.json')):
  dat=json.loads(f.read_text());q=dat['n'];assert q in ('Nmax','Tmax','Tmin') and dat['allow']==allow
  obj={'Nmax':-N,'Tmax':-T,'Tmin':T}[q];fl=F(dat['floor'])
  ans=fl*o;seen=set()
  for typ,key,coeff in dat['rows']:
   c=F(coeff);assert c and (typ,key)not in seen;seen.add((typ,key))
   if typ=='i':assert c>0;ans+=c*r[key]
   else:assert typ=='e';ans+=c*k[key]
  assert len(ans)==221 and ans==obj
  got[allow,q]=ceil(fl)*(1 if q=='Tmin'else -1);tot+=len(seen)
assert got==expected
print('PASS: both original-221 prices;',tot,'nonzero exact terms; kl T>=23346 and N<=5376')
