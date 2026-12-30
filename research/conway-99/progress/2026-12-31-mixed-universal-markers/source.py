"""Verify original-coordinate inequalities from integer sources; Python standard library only."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,ceil
from ast import literal_eval
import runpy,sys,json,tarfile,gzip,hashlib,base64
P=Path(__file__).resolve().parent;up=P.parent
if len(sys.argv)==7:
 at,base,stock,upper,station,flags=map(Path,sys.argv[1:]);data=at.read_bytes()
else:
 assert len(sys.argv)==1
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 base=up/'2026-12-24-rank38-global-small-shelf-prices/verify.py';stock=up/'2026-12-26-rank38-three-stock-whole-rank/check.py'
 upper=up/'2026-12-29-both018-026-no337-upper-envelope/verify.py';station=up/'2026-12-21-rank38-six-type-convex/replay.tar.gz';flags=up/'2026-12-29-no026-complete337flags/flags.py'
assert hashlib.sha256(station.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
canon=runpy.run_path(str(flags))['canonical']
with tarfile.open(station,'r:gz')as f:raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
idx={(t,wr,tuple(z)):i for i,line in enumerate(raw)if isinstance(line,list)for t,wr,z in[line]}
def matrices(bfree):
 if bfree:
  src=stock.read_bytes();assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
  r,k,ar,D,N,a,b,x,v,L,o=runpy.run_path(str(stock))['replay'](data,base.read_bytes(),None)
  assert 'B0' not in k
  Fa=ar['G014']/2;g=ar['G121'];B=ar['G337'];T=L[26]-4*g;r['FM']=ar['G222']-2*Fa;r['highF']=54*o-Fa;r['hiD']=141*o-D;r['a10']=12*D-a[10]
  r['M16']=11*a[10]-2*sum(z.count(16)*t for (z,j),t in v.items() if isinstance(z,tuple))
  H=ar['C028']/2;U=v[(22,22,28),1];M=v[(20,24,28),1];z0=sum(j*v[(16,28,28),j] for j in range(3))
  r['025']=25*H-v['c',4];r['H0']=21*H+9*z0-M-U;r['secD']=140*D-2*sum(b.values());r['rank44']=256*D+2*sum(i*i*z for i,z in b.items())-F(256,44)*(D+2*sum(b.values()))
  for j in(3,5,6,8):k['b'+str(j)]=b[j]
  r['actual:a']=344*ar['U125'];r['actual:u']=344*ar['U127'];r['Nat5000']=2*sum(a.values())-10000*N+5000*5001*o
 else:
  argv=sys.argv[:];sys.argv=[str(upper),str(at),str(base),str(stock)] if len(argv)==7 else [str(upper)]
  en=runpy.run_path(str(upper));sys.argv=argv
  r,k,o,L,D,N,ar,T,Fa,g,a,b,x,v=[en[t]for t in 'r k o L D N ar T Fa g a b x v'.split()]
 return r,k,o,L,D,N,ar,T,Fa,g,a,b,x,v
def support(setup,allow,bfree):
 rr,kk,o,L,D,N,ar,T,Fa,g,a,b,x,v=setup;r=rr.copy();k=kk.copy()
 B=ar['G337'];J=ar['C222'];s0=ar['C123']-99*o;s1=344*(ar['W123']-ar['C123'])-14*Fa;E=693*r['atom770'];E1=693*344*(r['atom769']-r['atom770'])
 H=ar['C028']/2;U=v[(22,22,28),1];M=v[(20,24,28),1];c4=v['c',4];nn=N+2*sum(a.values());exc=6*s0-E
 act={'a':344*ar['U125'],'u':344*ar['U127'],'c':ar['G226'],'d':D,'g':g,'k':L[24],'l':L[20],'v':ar['G228'],'w':ar['G230']};tar=act.copy()
 for l,c in {'d':16,'l':20,'k':24}.items():tar[l]+=a[(36-c)//2]+b.get((32-c)//2,0)+x.get((34-c)//2,0)+sum(y for(z,j),y in v.items()if isinstance(z,tuple)and c in z)
 tar['d']+=sum(b.values())+sum(x.values());lookup={}
 for l,(q,c)in dict(d=(0,16),l=(0,20),k=(0,24),g=(1,21),c=(2,26),v=(2,28),w=(2,30),a=(1,25),B=(3,37)).items():
  ids=set();tri=set()
  for t in (2,3):
   for ne in range(2 if t==2 else 4):
    ty=ne if t==2 else 'T'+str(ne);ed=set([(0,1),(1,2),(0,2)][:ne])
    for signs in product((-1,0,1),repeat=t):
     wt=tuple(canon(q,c,ed,signs))
     for cc in ('W','C'):
      if(ty,cc,wt)in idx:
       i=idx[ty,cc,wt];ids.add(i)
       if t==3:tri.add(i)
  lookup[l]=ids
  if l not in 'aB':tar[l]+=sum(r['atom'+str(i)]for i in ids)
  if l=='B'and not bfree:
   for i in tri:k['zeroB/'+str(i)]=r['atom'+str(i)]
 for l in set(act)-set(allow):
  if l=='a'and 'd'in allow:k['abs/a']=act['a'];continue
  k['abs/'+l]=tar[l]
  for i in lookup.get(l,()):k['clear/'+str(i)]=r['atom'+str(i)]
 for i in(258,331,1151):k['nativeNull/'+str(i)]=r['atom'+str(i)]
 r['floorS0']=s0;r['floorS1']=s1;r['E0s']=s0-E;r['E1s']=s1-E1
 if not bfree:
  for l in allow:r['active/'+l]=act[l]-o
 # no positivity row for B or for other marker families in the unrestricted proof
 if 'k'not in allow and ('l'not in allow or'w'not in allow):r['F1']=o-Fa
 if ('k'not in allow or 'g'not in allow and 'a'not in allow)and('l'not in allow or'w'not in allow):r['F8']=8*o-Fa
 if 'd'not in allow:
  r['seven']=7*H-c4;r['U3']=3*H+12*exc+3*M-U;r['U14']=14*H+5*exc-U;r['Uc']=c4+9*exc+2*M-U
  cap=1 if 'l'not in allow and 'k'not in allow else 6 if 'l'not in allow else 8 if 'k'not in allow else 9
  if 'g'not in allow:r['spl26']=cap*T-a[5];r['spl26p']=(cap-1)*a[5]-2*v[(22,24,26),0]-4*v[(20,26,26),0]
  for j in range(7):r['ntp/'+str(j)]=2*U+2*M-2*j*c4+j*(j+1)*H
  if 'k'not in allow or'l'not in allow:
   r['unit028N']=3*H+3*exc-c4;r['unit028U']=3*H+12*exc-U;r['unitU1']=c4+9*exc-U
   for hh,cc,uu,t,pre in [(H,c4,U,6,'c'),(L[28]-H,a[4]-c4,v[(22,22,28),0],3,'o')]:
    r[pre+'pu']=t*hh-cc;r[pre+'bu']=(t-1)*cc-2*uu
    for j in range(t):r[pre+'bt/'+str(j)]=2*uu-2*j*cc+j*(j+1)*hh
   if 'c'not in allow:
    for u in range(10,42,2):
     m=F(5*(2*u+1)-27,18)*J-F(5*u*(u+1),18)*o;hh=H-m
     r[f'freeH/{u}']=hh-exc;r[f'freeU/{u}']=3*hh+12*exc-U;r[f'freeC/{u}']=3*hh+3*exc-c4
     for j in range(1,7):r[f'freePow/{u}/{j}']=2*U-2*j*c4+j*(j+1)*hh
 X=v[(16,24,32),0];Y=v[(22,24,26),0];Z=v[(24,24,24),0];Tp=v[(20,24,28),0]+M
 r['true24Private']=8*L[24]+X+Tp-a[6]
 if 'l'not in allow and 'd'not in allow:r['true24Pairs']=7*a[6]-2*Y-6*Z
 for j in range(12):r['true24Tan/'+str(j)]=2*(X+Y+Tp+3*Z)-2*j*a[6]+j*(j+1)*L[24]
 return r,k,N,J,nn,a,v,Fa,o

