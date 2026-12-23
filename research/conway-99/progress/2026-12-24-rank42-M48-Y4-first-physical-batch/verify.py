from pathlib import Path
import sys,ast,zlib,json,base64,math,hashlib
from fractions import Fraction as F
from collections import Counter
from itertools import product

def bootstrap():
 p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp'); top=p/'conway-root-m48-high-v2-dec24/verify.py'
 assert hashlib.sha256(top.read_bytes()).hexdigest()=='5fe28efb66c3bb60c55b6c9ad6f0a5fa1a27816acd14a2991347d66fbb6539d3'
 sys.argv=['x','--base',str(p/'conway-Y8-complete-root/verify.py'),'--t0',str(p/'conway-Y16-t0-root/verify.py'),'--t2',str(p/'conway-Y16-t2-root/verify.py'),'--square',str(p/'conway-M49-Y0-final-square-root/verify.py'),'--legacy',str(p/'conway-M50-Y36-32-root/verify.py'),'--ordinary',str(p/'conway-r42-ledger-root/ordinary.log'),'--singleton',str(p/'conway-M48-singleton335-17-root/verify.py'),'--rich',str(p/'conway-r42-high-root/rank42-one-fano-rich.tar.gz'),'--census',str(p/'conway-r42-allM-phase-root/census.py'),'--sg-cache',str(top.with_name('angular.cache')),'--W','520']
 l=top.read_text().splitlines();env={'__file__':str(top),'__name__':'audit'};exec('\n'.join(l[:48]).replace("sys.argv=['x','48','1']","sys.argv=['x','48','1/2']"),env);nt=env['NT'];nt['SG_STK']=env['SG']
 code=None
 nt['ORIG']=env['OO'];return nt,code
P8=[(1,0),(2,2),(0,1),(5,2),(6,0),(5,5),(0,6),(2,5)]
from functools import lru_cache

nt,src=bootstrap()
m=48;t=Y=F(1,2);M=nt['M'];O=nt['ORDER']
# Vec (the public tuple subtype) is installed by the public input layers, here construct directly.
class Vec(tuple):
 def __new__(cls,l):return super().__new__(cls,map(F,l))
 def __rmul__(self,y):return Vec(y*x for x in self)
 def __add__(self,o):return Vec(x+y for x,y in zip(self,o))if o!=0 else self
 __radd__=__add__
M=[Vec(v)for v in M]
@lru_cache(None)
def fixed(W):
 Z={};ea=[];eb=[];ek=[];ua=[];ub=[];uk=[]
 def col(k):
  if k not in Z:Z[k]=len(Z)
  return Z[k]
 def eq(k,r,b):ea.append(r);eb.append(F(b));ek.append(k)
 def le(k,r,b):ua.append(r);ub.append(F(b));uk.append(k)
 def rr(a,raw):
  return {col(('p',a,k)):v for k,v in enumerate([raw[0]+a*raw[3]+W*raw[1]+t*raw[2],*raw[4:]])if v}
 for a in range(49):
  for k in range(14):col(('p',a,k))
 for j,raw in enumerate(nt['R']):
  eq(('stock',j),{i:v for a in range(49)for i,v in rr(a,raw).items()},0)
 for k,b in enumerate([99,22*m,m*(m+21)]):eq(('A',k),{Z['p',a,0]:a**k for a in range(49)},b)
 for a in range(49):
  for j,raw in enumerate(M):le(('pt',a,j),{i:-v for i,v in rr(a,raw).items()},0)
 sels=[(1,25),(2,30),(2,32),(3,33),(3,35),(4,44)];weights=[8,4,2,12,6,12]
 nb=[(W+Y+t-1)/2,(3*W+Y+5*t-6*m+275)/4,313-6*m-Y,m-(95+Y+t)/2,F(Y),t];X=[]
 for i,(a0,n0)in enumerate(sels):
  raw=sum((F(x)+F(a0,9))*M[j]for aa,nn,x,j in nt['ORDER'] if(aa,nn)==(a0,n0));v=Counter()
  for a in range(m+1):
   tmp=[raw[0]+a*raw[3]+W*raw[1]+t*raw[2],*raw[4:]]
   for k,c in enumerate(tmp):
    if c:v[Z['p',a,k]]+=a*c
  X.append(v);yb=col(('jbb',i))
  for ell in range(-65,66):
   eta=F(14*m*a0,9)+7*(ell+F(1,2));row=Counter({k:-2*eta*c for k,c in v.items()});row[yb]=-1;le(('J',i,ell),row,nb[i]*(eta**2-F(49,4)))
 for u0,u in enumerate(nt['ENERGIES']):
  rhs=0;row=Counter();mn=[min(v[k]for v in u.cr)for k in range(4,17)]
  for a,v in enumerate(u.cr[:m+1]):
   cc=[v[0]+W*v[1]+t*v[2],*[v[k]-mn[k-4]for k in range(4,17)]]
   for j,mul in u.loc[a]:
    vr=M[j];rs=[vr[0]+a*vr[3]+W*vr[1]+t*vr[2],*vr[4:]]
    for k,c in enumerate(rs):cc[k]+=F(mul,10**13)*c
   for k,c in enumerate(cc):
    if c:row[Z['p',a,k]]+=c
  if len(u.tau)==6:
   for i,ta in enumerate(u.tau):
    wt=F(weights[i],98);a0=sels[i][0];off=F(14*m*a0,9);di=min((ta-off)%7,(off-ta)%7)
    rhs-=wt*(ta*ta-di*di)*nb[i];row[Z['jbb',i]]+=wt
    for k,c in X[i].items():row[k]+=2*wt*ta*c
  le(('energy',u0),row,rhs)


 return Z,ea,eb,ek,ua,ub,uk

def setup(W,enc):
 nums=json.loads(zlib.decompress(base64.b64decode(enc)))
 Z,ea,eb,ek,ua,ub,uk=fixed(W);lhs=Counter();rhs=F(0);bb=[];et=0
 for i,k in nums:
  if not k or i>=len(ek) and k<0:continue
  ix=i-len(ek); row,b=(ea[i],eb[i])if ix<0 else (ua[ix],ub[ix]);assert ix<0 or k>=0
  for j,v in row.items():lhs[j]+=k*v
  rhs+=k*b
  if ix<0 and ek[i]==('A',2):et+=14*k
  if ix>=0 and uk[ix][0]=='energy':bb.append((uk[ix][1],k))
 atoms=[5,29,62,37,97,1,3,6,8,9,11,17,20];uSite=[];uAll=[]
 for j in atoms:
  site=[];total=[]
  for a,n,g,k in O:
   if k!=j:continue
   v=sum((M[k0]for aa,nn,x,k0 in O if(aa,nn)==(a,n)),Vec([0]*17));assert not any(v[3:]);nfield=v[0]+W*v[1]+t*v[2]
   site.append(nfield);gain=99
   if g:gain=min(gain,n//(g*g))
   if g*(g+1)>0:gain=min(gain,(n-11*a)//(g*(g+1)))
   total.append(gain*nfield)
  uSite.append(min(site));uAll.append(min(total))
 nb=[(W+Y+t-1)/2,(3*W+Y+5*t-6*m+275)/4,313-6*m-Y,m-(95+Y+t)/2,Y,t]
 qlo=sum(min(0,lhs[Z['jbb',i]])*4000000*b for i,b in enumerate(nb))
 ff=[[lhs[Z['p',a,j]]for j in range(14)]for a in range(49)]
 defaults=[min(0,min(f[j]for f in ff))for j in range(1,14)]
 # Physical per-station and whole-population bounds may both be used.
 # Use the two exact moments of the station occupancy, rather than 49 independent boxes.
 AA=22*m;N=99
 def hull(y):
  pts={}
  for a in range(AA//N+1):
   for b in range(AA//N+1,m+1):
    x=AA*(a+b)-N*a*b;v=F((N*b-AA)*y[a]+(AA-N*a)*y[b],b-a)
    if x not in pts or v<pts[x]:pts[x]=v
  h=[]
  for x,v in sorted(pts.items()):
   while len(h)>=2:
    xa,va=h[-2];xb,vb=h[-1]
    if (vb-va)*(x-xb)<(v-vb)*(xb-xa):break
    h.pop()
   h.append((x,v))
  return h
 tabs=[]
 for pctl in (-1,0,2,4,7,10,20,30,48):
  fees=([F(0)]*13 if pctl==-1 else [min(0,sorted(f[j]for f in ff)[pctl])for j in range(1,14)])
  const=qlo+sum(v*b for v,b in zip(fees,uAll))
  ya=[f[0]+sum(min(0,x-v)*u for x,v,u in zip(f[1:],fees,uSite))for f in ff]
  tabs.append(hull(ya));tabs[-1]=[(x,val+const-rhs)for x,val in tabs[-1]]
 @lru_cache(None)
 def lo(T):
  x=m*(m+21)+14*T
  return max(next(y+(yy-y)*F(x-a,b-a)for (a,y),(b,yy)in zip(h,h[1:])if x<=b)for h in tabs)
 return lo,et,bb
@lru_cache(None)
def pv(W,E,T,j):
 A2=m*(m+21)+14*T;u=nt['ENERGIES'][j];hh=u.hh(t,W);h=next(y+(yy-y)*F(A2-x,xx-x)for (x,y),(xx,yy)in zip(hh,hh[1:])if A2<=xx);return h-u(t,W,E,T)
def scan(WW,prices):
 OO=nt['ORIG'];body=OO['body'];i=body.index('def summary(');s=body[i:body.index('   @lru_cache(None)',i)].replace('for W in range(99,630):','for W in SCAN:').replace('bad=[];ok=0','bad=[];ok=0;nraw=nold=0;price=None')
 s+="""
   top=min(M-1,floor((54*r-rho+164*M+14254-36*W-24*Y-37*t)/84))
   for T in range(lo,T1+1):
    nraw+=1;q0=(M*(M-1)-2*T)%M;extra=max(0,F(M-2*top,M)*q0*(M-q0))
    if any(u(t,W,E,T)>0 for u in ce) or any(u(t,W,E,T)+extra>0 for u in fs):continue
    nold+=1
    if price is None:price=[prep(W,q)for q in (PRE[:CUT] if W<=498 else PRE[CUT:])]
    if not any(lo0(T)-et*T>sum(k*cost(W,E,T,ix)for ix,k in bb)for lo0,et,bb in price):bad.append((E,T))
  print('FULL',W,ok,nraw,nold,len(bad),flush=True)
  if bad:print('KEEP',W,bad[:3],bad[-3:],flush=True)
  if W in EXPECT:assert (ok,nraw,nold,len(bad))==tuple(EXPECT[W]),(W,len(bad))
  wipe()
"""
 OO.update(SCAN=WW,prep=setup,PRE=prices,cost=pv,wipe=lambda:(fixed.cache_clear(),pv.cache_clear()),EXPECT=expected,CUT=data['highStart'])
 exec(s,OO);OO['summary'](F(1,2))
if __name__=='__main__':
 data=json.loads(Path(__file__).with_suffix('.json').read_text());expected={int(w):t for w,t in data['table'].items()};scan(sorted(expected),data['prices']);print('VERIFIED selected M48/Y4 W layers',flush=True)
