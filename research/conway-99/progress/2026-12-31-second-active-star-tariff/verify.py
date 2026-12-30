from pathlib import Path
from fractions import Fraction
from math import comb
import subprocess,sys,hashlib,tempfile,json,runpy,shutil
if not __debug__:raise RuntimeError('assertions required')
P=Path(__file__).resolve().parent;up=P.parent
old=up/'2026-12-29-rank38-no018-genuine026-at-least19';geo=up/'2026-12-29-rank38-fano-actual-anchor-price';args=sys.argv[1:];other=[]
if args:
 assert len(args)==5;old,geo=map(Path,args[:2]);other=args[2:]
def pin(f,h):assert hashlib.sha256(f.read_bytes()).hexdigest()==h,(f,h)
pin(old/'verify.py','c1b6ef96ac1a9678d3c4b14a417b2d69a1c2e063a9755def7d6003c09f519198')
pin(old/'price.json','e1a44a96b4a3858ad91c4089a8ff802b2fa09acdde44e96e6c5678088ba3272e')
sys.argv=[str(old/'verify.py'),*other];e=runpy.run_path(str(old/'verify.py'));F=Fraction
r,k,o=e['r'],e['k'],e['o'];T,Fa,D,g=[e[n]for n in ['T','Fa','D','g']]
I=2772*o-g-8*D
assert r['newActive']==I and r['lim141']==141*o-D
bank={('i','newActive'):3275,('i','lim141'):13620};hold={};res=0*o
for t,j,a in e['terms']:
 a=F(a)
 assert t=='e' or t=='i' and a>0
 if (t,j) in bank:hold[t,j]=a
 else:res+=a*(r if t=='i'else k)[j]
assert hold==bank and len(e['terms'])==95
assert res==1801*T+13104*Fa-399873*o-13620*(141*o-D)-3275*I
print('PASS full 221 and reserved 2+remaining 93 terms',flush=True)
def tau(n,k):q,r=divmod(n,k);return k*comb(q,2)+q*r
with tempfile.TemporaryDirectory()as tmp:
 d=Path(tmp);subprocess.run(['c++','-O2','-std=c++17',str(P/'local.cpp'),'-o',str(d/'local')],check=True)
 out=subprocess.run([d/'local'],capture_output=True,text=True,check=True).stdout.splitlines();assert len(out)==11
 states={(0,0)}
 for i,line in enumerate(out):
  v,rest=line.split(':');v=int(v);assert v==4+i;states.update((v,m) for m in map(int,rest.split()))
 assert [max((m for a,m in states if a==k),default=-1)for k in range(4,15)]==[1,-1,3,6,8,11,15,19,23,23,23]
 assert all(12*m<=23*k and m<=k+11 for k,m in states)
 print('PASS local states',len(states),out,flush=True)

 # At D<=127 the first retained budget alone is already at least 190680.
 # Keep min number of active tips for each exact (deficit, capped parity count).
 reduced={}
 for k,m in states:reduced[m]=min(reduced.get(m,100),k)
 lo=128;lim=23*99-16*lo; inf=9999;dp={(0,0):0}
 for _ in range(99):
  nn={}
  for m,k in reduced.items():
   dd=23-m;bit=1-m%2
   for (delta,p),v in dp.items():
    if delta+dd<=lim:
     key=delta+dd,min(9,p+bit);nn[key]=min(nn.get(key,inf),v+k)
  dp=nn
 stats=[]
 for q in range(lo,142):
  K=dp[2277-16*q,9];i=max(0,2*((K+1)//2)-8*q);value=13620*(141-q)+3275*i
  stats.append((q,K,i,value))
 loss=min(v for _,_,_,v in stats); assert loss==189950 and stats[-1]==(141,1185,58,loss)
 assert 13620*(141-(lo-1))>loss
 print('PASS global integer curve',stats,'minimum',loss,flush=True)
 for fn,h in [('geometry.py','b146ad301a60d3668db00050f0dbaa17780b5c9b4a4bda8b8f7f7b62a650870e'),('survey.py','f76e9fc8ee81e5d6f7faf6d8e58a180aa234f8782e3db1c0824169bf6700c110'),('tiers.py','7676ef2bce4c115395c5a4b188d4aff4324c5f6c272d8eb65d68c5a516a0b1ec'),('fibres.py','55e5346ce5d94c1e5dd91c79f494181be819089eb3fd08de08123774a366e097')]:
  pin(geo/fn,h);shutil.copyfile(geo/fn,d/fn)
 for fn in ['tiers.py','fibres.py']:subprocess.run([sys.executable,'-IBu',d/fn],check=True,stdout=subprocess.DEVNULL)
 rows=json.loads((d/'reanchor.json').read_bytes());assert sorted(n for n,s,rs in rows)==[6]*11+[7]*4
 bounds=[]
 for f in range(55):
  small=(18*tau(f,5)-f*(36-f)+26)//27
  large=min((v[str(f)][0]for n,s,v in rows if str(f)in v),default=100000)
  pure=max(0,tau(f,10),min(small,large));aff=(399873+loss-13104*f+1800)//1801
  bounds.append(max(1,pure,aff))
 assert (min(bounds),[j for j,u in enumerate(bounds)if u==min(bounds)])==(63,[37])
 print('all F=0..54',bounds)
 print('PASS 1801T+13104F >=',399873+loss,'; T>=63; equality requires F=37')
