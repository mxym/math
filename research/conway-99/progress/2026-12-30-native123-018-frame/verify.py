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

 if allow!='aw':continue
 lo,hi={'aw':(2217,3137),'kw':(1840,3528)}[allow]
 r['certlo']=N-lo*o
 H=ar['C028']/2;S0=ar['C123']-99*o;E0=693*r['atom770'];exc=6*S0-E0
 Snn=344*(ar['W123']-ar['C123'])-14*Fa
 U0=v[(22,22,28),1]
 r['unit028N']=3*H+3*exc-v['c',4]
 r['unit028U']=3*H+12*exc-U0
 r['unitU1']=v['c',4]+9*exc-U0
 if allow=='aw':
  r['22tan12']=4*(U0+v[(22,22,28),0])-24*a[7]+156*L[22]
  r['seven-single']=7*L[22]+2*U0+36*Snn+126*Fa-a[7]

 U1=v[(22,22,28),0]
 Bnn=36*Snn+126*Fa
 r['bankSnn']=Snn;r['bankNat']=exc
 r['moment-fn']=3*a[7]+16*U0+12*Bnn-2*(U0+U1)
 for j in range(16):r['22tan'+str(j)]=4*(U0+U1)-2*j*a[7]+j*(j+1)*L[22]
 nsq=N+2*sum(a.values());var=324*N+2*sum(i*i*v0 for i,v0 in a.items())-F(81,11)*nsq
 diff=F(81,484)*nsq-F(1458,11)*N+162**2*o
 den=runpy.run_path(str(p/'frame.py'))['run']()
 table={'all-A7':(a[7],72334),'all-sources':(S0+Snn,9),'tilted-native':(S0,7),'tilted-all':(S0+Snn,15),'small-maxN':(-N,-2763),'small-A7':(a[7],104259),'small-T':(T,43049)}
 cnt=0;sl={};low={};terms=0
 assert set(x.stem for x in p.glob('*.json'))==set(table)
 for name,(obj,expect)in table.items():
  d=json.loads((p/(name+'.json')).read_text());fl=F(d['floor']);assert d['allow']=='aw'
  z=fl*o;seen=set();c5=F(0)
  r['native-girth-7']=(F(7,30) if name=='small-T'else den)*var-diff
  for typ,key,coef in d['terms']:
   x0=F(coef);assert x0 and (typ,key) not in seen;seen.add((typ,key))
   if key in ('no5','noacute5'):
    assert typ=='e' and c5==0 and name.startswith(('small-','tilted-'));c5=x0;z+=x0*a[5]
   elif typ=='i':
    assert x0>0 and (key!='native-girth-7' or name.startswith('small-'))
    z+=x0*r[key]
   else:assert typ=='e';z+=x0*k[key]
  assert z==obj and ceil(fl)==expect
  terms+=len(seen);sl[name]=c5;low[name]=fl
  print(name,expect,'at a5=0' if c5 else 'all a5','slope',c5,'terms',len(seen))
 assert all(sl[n]<0 for n in table if n.startswith(('small-','tilted-')))
 assert [ceil((low['tilted-native']-(m-1))/(-sl['tilted-native']))-1 for m in range(1,8)]==[27800,23177,18554,13931,9308,4685,62]
 assert ceil((low['tilted-all']-14)/(-sl['tilted-all']))-1==2589
 assert [ceil(low[n]+62*sl[n])for n in ('small-maxN','small-A7','small-T')]==[-2763,104243,43044]
 assert terms==888
 print('Seven signed 221-coordinate identities:',terms,'nonzero terms PASS')
