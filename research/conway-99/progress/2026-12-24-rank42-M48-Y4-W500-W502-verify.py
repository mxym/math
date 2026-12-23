from pathlib import Path
import sys,ast,zlib,json,base64,math,hashlib
from fractions import Fraction as F
from collections import Counter
from itertools import product

BOOTROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp')
EXPECTED_JSON='086738ac3c8204d5fe7ff461e11808669e161d25a2d73c00df48d915648935f6'
def bootstrap():
 p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp'); top=p/'conway-root-m48-high-v2-dec24/verify.py'
 assert hashlib.sha256(top.read_bytes()).hexdigest()=='5fe28efb66c3bb60c55b6c9ad6f0a5fa1a27816acd14a2991347d66fbb6539d3'
 sys.argv=['x','--base',str(p/'conway-Y8-complete-root/verify.py'),'--t0',str(p/'conway-Y16-t0-root/verify.py'),'--t2',str(p/'conway-Y16-t2-root/verify.py'),'--square',str(p/'conway-M49-Y0-final-square-root/verify.py'),'--legacy',str(p/'conway-M50-Y36-32-root/verify.py'),'--ordinary',str(p/'conway-r42-ledger-root/ordinary.log'),'--singleton',str(p/'conway-M48-singleton335-17-root/verify.py'),'--rich',str(p/'conway-r42-high-root/rank42-one-fano-rich.tar.gz'),'--census',str(p/'conway-r42-allM-phase-root/census.py'),'--sg-cache',str(top.with_name('angular.cache')),'--W','520']
 l=top.read_text().splitlines();env={'__file__':str(top),'__name__':'audit'};exec('\n'.join(l[:48]).replace("sys.argv=['x','48','1']","sys.argv=['x','48','1/2']"),env);nt=env['NT'];nt['SG_STK']=env['SG']
 code=next(z.value for z in ast.walk(ast.parse(l[48]))if isinstance(z,ast.Constant)and isinstance(z.value,str)and len(z.value)>200)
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
    if price is None:price=[prep(W,q)for q in (PRE[:CUT] if W<=502 else PRE[CUT:])]
    if not any(lo0(T)-et*T>sum(k*cost(W,E,T,ix)for ix,k in bb)for lo0,et,bb in price):bad.append((E,T))
  print('FULL',W,ok,nraw,nold,len(bad),flush=True)
  assert bad==RESID[W],(W,bad)
  for e,t0 in bad:
   d=last(W,e,t0,DUAL);assert d>0,(W,e,t0,d);print('FINAL',W,e,t0,d,flush=True)
  if W in EXPECT:assert (ok,nraw,nold,len(bad))==tuple(EXPECT[W]),(W,len(bad))
  wipe()
"""
 OO.update(RESID=RESID,last=exact,DUAL=DUAL,SCAN=WW,prep=setup,PRE=prices,cost=pv,wipe=lambda:(fixed.cache_clear(),pv.cache_clear()),EXPECT=expected,CUT=data['highStart'])
 exec(s,OO);OO['summary'](F(1,2))
@lru_cache(1)
def prep(W):
 Z,ea,eb,ek,ua,ub,uk=fixed(W);base=src[src.index('def makebase():'):src.index(' den=lcm(')].splitlines()
 # The source names the actual per-site flag inventories. Drop second-neighbour and full triangle-flow data
 # but preserve the exact global moments of each first-neighbour map.
 keep=base[:114]+base[199:204]+["   A[nm]=col(('inc1',nm,a))"]+base[205:207]+base[214:225]
 keep[1]=keep[1].replace('W=t=T=E=f=r=d2=r28=eK=Q(0);',"W=Q(%d);t=Q(1,2);f=W-99;r=2*W-6*MM0-6*YV-6*t-396-E;d2=14*T+21*MM0-Q(35*MM0**2,9);r28=28*MM0+12*W-2*YV+6*t-1298-12*f+2*E-2*T;eK=MM0*(MM0-1)//2-T;"%W)
 keep[0]="def makebase(E,T):"
 # Previous wv2 lower included in rule tail is inspected by array references; rest genuine.
 for i,ln in enumerate(keep):
  keep[i]=ln.replace('ma,3*r','ma,2*r').replace('cm(ty(1,wh),-1)),3*r','cm(ty(1,wh),-1)),2*r').replace('-14*MM0*f/9+21*r','-14*MM0*f/9+14*r')
 keep.extend([" for nm0,src0 in [('wu',lambda a:add(rr(a,M[5]),cm(col(('m',a)),-2))),('wm',lambda a:col(('m',a))),('wv',lambda a:col(('v',a)))]:","  for k in range(2):","   inc=add(*(cm(col(('inc1',nm0,a)),a if k else 1)for a in range(n)))","   sup=add(*(cm(src0(a),4*(MM0-a) if k else 14)for a in range(n)))","   eq(('incmom',nm0,k),add(inc,cm(sup,-1)))"," return Z,ea,eb,ek,ua,ub,uk"])
 ctx=nt.copy();exec(src[:src.index('SGB,SGF,SGR,SGG=')]+'\n'+'\n'.join(keep),ctx)
 return ctx['makebase']
def model(W,E,T):
 Z0,a,b,k,u,v,j=fixed(W);Z=dict(Z0);ea=list(a);eb=list(b);ek=list(k);ua=list(u);ub=list(v);uk=list(j);eb[ek.index(('A',2))]+=14*T
 A2=m*(m+21)+14*T
 for i,price in enumerate(nt['ENERGIES']):
  H=price.hh(t,W);v0=next(y+(yy-y)*F(A2-x,xx-x)for (x,y),(xx,yy)in zip(H,H[1:])if A2<=xx);ub[uk.index(('energy',i))]+=v0-price(t,W,E,T)
 zz,aa,bb,kk,uu,vv,jj=prep(W)(F(E),F(T))
 tab={}
 for name,i in zz.items():
  key,d=(name,1)
  if name[0]=='p'and name[2]>=14:key=('p',name[1],0);d=W if name[2]==14 else t
  if name[0]=='en':key=('p',name[1],0);d=E
  if key not in Z:Z[key]=len(Z)
  tab[i]=(Z[key],d)
 for eq,rs,bs,keys in [(1,aa,bb,kk),(0,uu,vv,jj)]:
  for row,bi,key in zip(rs,bs,keys):
   if isinstance(key,tuple)and key[0] in ('p','stock')or key in ('A','A2','N'):continue
   rr=Counter()
   for ii,x in row.items():
    jj,d=tab[ii];rr[jj]+=x*d
   if eq:ea.append(rr);eb.append(bi);ek.append(('aux',key))
   else:ua.append(rr);ub.append(bi);uk.append(('aux',key))
 return Z,ea,eb,ek,ua,ub,uk

def exact(W,E,T,enc):
 Z,ea,eb,ek,ua,ub,uk=model(W,E,T);K=Counter();rhs=0; rs=ea+ua;bs=eb+ub
 for i,k in json.loads(zlib.decompress(base64.b64decode(enc))):
  if i>=len(ea)and k<0:continue
  for j,v in rs[i].items():K[j]+=k*v
  rhs+=k*bs[i]
 ns=nt.copy();exec(src[:src.index('SGB,SGF,SGR,SGG=')],ns)
 def sc(aa,nn):
  raw=sum(M[k]for a,b,y,k in O if(a,b)==(aa,nn));assert not any(raw[3:]);return raw[0]+raw[1]*W+raw[2]*t
 f=W-99;R=2*W-690-E;atoms=[5,29,62,37,97,1,3,6,8,9,11,17,20];stock=[min(sc(aa,bb)for aa,bb,y,k in O if k==j)for j in atoms]
 nb=[(W+Y+t-1)/2,(3*W+Y+5*t-6*m+275)/4,313-6*m-Y,m-(95+Y+t)/2,Y,t];eK=m*(m-1)//2-T;r28=28*m+12*W-2*Y+6*t-1298-12*f+2*E-2*T
 by=Counter();vneg=Counter()
 for key,j in Z.items():
  if K[j]>=0:continue
  nm=key[0];k=key[1]
  if nm=='p':u=99 if key[2]==0 else 99*stock[key[2]-1]
  elif nm=='host':u=m*sc(*ns['HOSTCH'][k][0])
  elif nm=='virt':u=f*sc(*ns['VCH'][k][0])
  elif nm=='jbb':u=4000000*nb[k]
  elif nm=='inc1':u=14*{'wm':E,'wv':2*(f+E),'wu':99*stock[0]}[k]
  else:u={'m':E,'v':2*(f+E),'pm':6*E,'c':F(E,2),'q':eK,'kx':42*eK,'z':28*r28,'ru':3*R,'rp':3*R,'rn':36*R,'bz':2*99*stock[0],'class':m*f,'rflag':m*R,'pair':F(m*E,2),'VSQ':23*f*f}[nm]
  u=F(u);by[nm]+=K[j]*u;vneg[nm]+=1
 ans=sum(by.values())-rhs
 return ans

RESID={500:[],502:[(272,890),(274,891),(274,892),(276,892),(276,893),(276,894),(278,892)]}
DUAL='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'
if __name__=='__main__':
 path=BOOTROOT/'conway-y4-first-physical-root/verify.json';raw=path.read_bytes();assert hashlib.sha256(raw.rstrip(b'\n')).hexdigest()==EXPECTED_JSON or hashlib.sha256(raw).hexdigest()==EXPECTED_JSON
 data=json.loads(raw);expected={500:[19,262,262,0],502:[22,332,332,7]};scan([500,502],data['prices']);print('VERIFIED M48/Y4 W500,W502; zero survivors',flush=True)
