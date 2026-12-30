"""All-palette exact certificate first, independent of the auxiliary N=0 integer survey."""
from pathlib import Path
from fractions import Fraction as Q
from math import comb,ceil
import json,runpy,sys,hashlib,base64,tempfile,subprocess,shutil
if not __debug__:raise RuntimeError('assertions required')
P=Path(__file__).resolve().parent; up=P.parent
if len(sys.argv)==6:
 az,bp,st,star,geo=map(Path,sys.argv[1:]);data=az.read_bytes()
else:
 assert len(sys.argv)==1
 az=up/'2026-12-23-rank38-four-family-overlap-2986'
 data=base64.b64decode(b''.join((az/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 bp=up/'2026-12-24-rank38-global-small-shelf-prices/verify.py';st=up/'2026-12-26-rank38-three-stock-whole-rank/check.py'
 star=up/'2026-12-31-second-active-star-tariff';geo=up/'2026-12-29-rank38-fano-actual-anchor-price'
def pin(p,h):assert hashlib.sha256(p.read_bytes()).hexdigest()==h,p
pin(st,'20229b035cdf14d8e3d265988a0b49a7ade88faafcbcc31817c00d705a8c8dca')
r,k,ar,D,N,a,b,x,v,L,o=runpy.run_path(str(st))['replay'](data,bp.read_bytes(),None)
g=ar['G121'];T=L[26]-4*g;F=ar['G014']/2;J=ar['C222'];H=ar['G222'];I=2772*o-g-8*D
r['curv/126']=13*I-8*D+436*o;r['curv/139']=2*I-6*D+730*o
r['UisJ']=H-2*F-J
E=693*(344*r['atom769']-343*r['atom770']);r['squares56']=4158*o+E+6*F+2*b[4]-56*D
r['grid-priceIJ0']=r['rawedgebase']+(949-2866)*o+4*98406*r['atom1023']+49896*r['atom1823']
assert r['sid4']==L[24]-b[4]
for i in (258,331,1151):k['natnull'+str(i)]=r['atom'+str(i)]
assert 'Nabs'not in k and 'fh'not in r and 'B0'not in k and 'T.present'not in r
rr=0*o;ss=0*o;seen=set()
reserve={'curv/126':Q(11139,31),'curv/139':Q(5794,31),'UisJ':Q(17637),'sid4':Q(292),'squares56':Q(146),'grid-priceIJ0':Q(882)}
used={}
for t,n,c in json.loads((P/'price.json').read_bytes()):
 c=Q(c);assert c and (t,n)not in seen;seen.add((t,n))
 if t=='i':
  assert c>0 and (n in reserve or n.startswith(('atom','nonneg','(\'triWminusC\'',"['color'")))
  if n in reserve:used[n]=c;continue
  ss+=c*r[n]
 else:
  assert t=='e' and (n.startswith("['color'")or n=='eqpsi'or n.startswith('natnull'))
  ss+=c*k[n]
assert used==reserve and len(seen)==55
lhs=2399*T+18600*F+30223*N-1049215*o
for n,c in reserve.items():rr+=c*r[n]
assert ss==lhs-rr and len(lhs)==221
print('PASS unrestricted original 221, 55 exact terms including six reserved; no zero/positive family or fixed count',flush=True)
def tau(n,k):h,t=divmod(n,k);return k*comb(h,2)+t*h
with tempfile.TemporaryDirectory()as tmp:
 d=Path(tmp);pin(star/'local.cpp','67c7b0126e929e4b84ecb9347eba1a9c501fd4391039683857026e1b2a20de27')
 subprocess.run(['c++','-O2','-std=c++17',str(star/'local.cpp'),'-o',str(d/'loc')],check=True)
 states={(0,0)}
 for line in subprocess.run([d/'loc'],check=True,capture_output=True,text=True).stdout.splitlines():
  s,t=line.split(':');states.update((int(s),int(m))for m in t.split())
 assert len(states)==116 and all(12*m<=23*s for s,m in states)
 mk={m:min(k for k,n in states if m==n)for _,m in states};lim=23*99-16*128;dp={(0,0):0}
 for _ in range(99):
  ne={}
  for (v,p),w in dp.items():
   for m,k0 in mk.items():
    j=v+23-m
    if j<=lim:
     key=j,min(9,p+1-m%2);ne[key]=min(ne.get(key,99999),w+k0)
  dp=ne
 ii=[2*ceil(Q(4*j,23))if j<128 else max(0,2*((dp[2277-16*j,9]+1)//2)-8*j)for j in range(142)]
 assert ii[128:]==[48,48,50,52,48,50,52,54,52,54,56,52,56,58]
 curves=[(13*i-8*j+436,2*i-6*j+730)for j,i in enumerate(ii)]
 assert all(min(c)>=0 for c in curves)
 penalties=[reserve['curv/126']*c+reserve['curv/139']*v for c,v in curves]
 print('PASS both global lower hull lines for all 142 D and 99 stations',flush=True)
 for fn,h in [('geometry.py','b146ad301a60d3668db00050f0dbaa17780b5c9b4a4bda8b8f7f7b62a650870e'),('survey.py','f76e9fc8ee81e5d6f7faf6d8e58a180aa234f8782e3db1c0824169bf6700c110'),('tiers.py','7676ef2bce4c115395c5a4b188d4aff4324c5f6c272d8eb65d68c5a516a0b1ec'),('fibres.py','55e5346ce5d94c1e5dd91c79f494181be819089eb3fd08de08123774a366e097')]:
  pin(geo/fn,h);shutil.copyfile(geo/fn,d/fn)
 for fn in ('tiers.py','fibres.py'):subprocess.run([sys.executable,'-IBu',d/fn],stdout=subprocess.DEVNULL,check=True)
 rows=json.loads((d/'reanchor.json').read_bytes());assert sorted(n for n,s,rs in rows)==[6]*11+[7]*4
 vals={}
 for f in range(55):
  small=ceil(Q(18*tau(f,5)-f*(36-f),27));large=min((v[str(f)][0]for n,s,v in rows if str(f)in v),default=10**5)
  for j,penalty in enumerate(penalties):
   vals[f,j]=max(1,tau(f,10),min(small,large),ceil((1049215-18600*f+penalty)/2399))
 assert min(vals.values())==97 and sorted(k for k,v in vals.items()if v<=98)==[(44,139)]
 assert ceil((1049215-18600*44+reserve['UisJ'])/2399)==104
 print('N=0: fixed F minima',[min(vals[f,j]for j in range(142))for f in range(55)])
 print('PASS all 55 F x 142 D, T>=97; T=97 or 98 only F44,D139,I52,H=2F+J; no realizability asserted')
