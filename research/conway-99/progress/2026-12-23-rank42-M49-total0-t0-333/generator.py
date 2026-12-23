from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb


def chi(n):
    return (0, 1, 1, -1, 1, -1, -1)[n % 7]


@cache
def bernoulli(k):
    if k == 0:
        return Fraction(1)
    return -sum(comb(k + 1, i) * bernoulli(i) for i in range(k)) / (k + 1)


@cache
def series(k, character_on_divisor):
    constant = 0
    if character_on_divisor:
        generalized = sum(chi(a) * comb(k, j) * bernoulli(j) *
                          Fraction(a, 7)**(k-j)
                          for a in range(1, 7) for j in range(k + 1))
        constant = -7**(k-1) * generalized / (2*k)
    return [constant] + [
        sum(d**(k-1) * chi(d if character_on_divisor else n//d)
            for d in range(1, n + 1) if n % d == 0)
        for n in range(1, 15)]



cut=28
@cache
def form(k, left):
    small = series(k, left)
    return small + [
        sum(d**(k-1)*chi(d if left else n//d) for d in range(1, n+1) if n%d == 0)
        for n in range(len(small), cut+1)]


from functools import reduce
from fractions import Fraction as F
from math import gcd,lcm
import sympy as sm
def simp(v):
 q=[F(x) for x in v];d=lcm(*(x.denominator for x in q));z=[int(d*x) for x in q];g=reduce(gcd,z,0) or 1
 return [x//g for x in z]
@cache
def hp(d,ip,v2,n):
 f=[F(1)]
 for j in range(d//2):f.append(-f[-1]*F((d-2*j)*(d-2*j-1),2*(j+1)*(n+2*d-2*j-4)))
 L=lcm(*(c.denominator for c in f))
 return sum(int(c*L)*ip**(d-2*j)*v2**j for j,c in enumerate(f))
@cache
def fourier(RR,d):
 def conv(a,b):
  return [sum(a[i]*b[j-i] for i in range(j+1))for j in range(28)]
 k=22+d;dim=1+2*(k//3);bs={};ws={}
 for a,l,r in product(range(3,k//2+1,2),(0,1),(0,1)):
  b=k-a;x=list(map(F,conv(form(a,l),form(b,r))));pw=(2*l-1)*((a-1)//2)+(2*r-1)*((b-1)//2);y=[F(7)**pw*u for u in conv(form(a,1-l),form(b,1-r))]
  for i in range(dim):
   c=x[i]
   if not c:continue
   if i not in bs:bs[i]=[z/c for z in x];ws[i]=[z/c for z in y];break
   x=[z-c*t for z,t in zip(x,bs[i])];y=[z-c*t for z,t in zip(y,ws[i])]
 assert len(bs)==dim,(len(bs),dim,d)
 mat=sm.Matrix([bs[i][:22]+[v*7**(RR//2-11+d//2)for v in ws[i][:4]]for i in sorted(bs)])
 return [simp(list(col)) for col in mat.nullspace()]
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from math import isqrt,gcd,lcm
import sympy as sm
from pathlib import Path
import sys,types
illegal={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,37)}
def basic(a,t):
 return t>=11*abs(a) and (t-a)%2==0 and not(abs(a)==0 and 0<t<14) and not(abs(a)==1 and t<=19) and (abs(a),t) not in illegal and not(abs(a)==2 and t==24)
S={'basic':basic}
W0,T0,Y0,M0=sm.symbols('W t Y M');sy=(W0,T0,Y0,M0)
import hashlib
assert hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()=='32bbc98cf15ba38b1ad36e59d783d62edd3d0bc79e3a80ffc34204bf59ae6938'
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()=='f9f102387087e26697c8666be20fb69e6f4e07588e2fc1db14a08652eb94c54b'
stock={}
for ln in Path(sys.argv[2]).read_text().split('START\n')[1].splitlines():
 if not ln.startswith('('):continue
 kk,z=ln.split(') ',1);kk=tuple(map(int,kk[1:].split(',')));m=sm.sympify(z);stock[kk]=[F(m.coeff(v))for v in sy]+[F(m.subs({v:0 for v in sy}))]
import runpy,collections,json,zlib,base64
G=runpy.run_path(sys.argv[3]);D=G['D'];D=dict(D)
for (a,b,x,y),co in list(D.items()):
 if a==0:D[a,b,-x%7,-y%7]=co
stg=sorted(D)
for a,b in stock:
 rs=[(x,y)for x in range(7)for y in range(7)if (9*b-11*a*a-6*(x*x+y*y))%7==0]
 assert set(rs)==set((x,y)for aa,nn,x,y in stg if (aa,nn)==(a,b)),(a,b,rs)
assert {','.join(map(str,k)):[str(z)for z in v]for k,v in stock.items()}=={"0,0":["0","0","0","0","1"],"0,22":["3/4","3/4","-1/4","1/2","-91/4"],"0,26":["3/2","-1/2","-1/2","5","187/2"],"0,28":["12","6","-2","28","-1298"],"0,30":["27/4","-5/4","-41/4","85/2","10581/4"],"0,32":["3","-1","11","58","12544"],"0,34":["-9/2","15/2","47/2","115","89051/2"],"0,36":["0","-32","-8","344","138514"],"0,38":["15/2","-5/2","31/2","607","870989/2"],"0,40":["-12","12","-2","1000","1269310"],"0,42":["-324","-268","-76","1270","3590068"],"1,23":["1","0","0","0","0"],"1,25":["1/2","1/2","1/2","0","-1/2"],"1,29":["-1","-6","0","5","495"],"1,31":["13/2","9/2","5/2","3","5365/2"],"1,33":["0","-9","-5","15","10232"],"1,35":["12","10","-1","20","36838"],"1,37":["18","70","14","28","123994"],"1,39":["29/2","23/2","-25/2","85","768343/2"],"1,41":["19/2","-53/2","-13/2","208","2269417/2"],"1,43":["16","148","-17","160","3167528"],"2,22":["0","0","0","1","0"],"2,30":["3/4","5/4","1/4","-3/2","275/4"],"2,32":["0","0","-1","-6","313"],"2,34":["3/2","3/2","-1/2","-20","3367/2"],"2,36":["14","24","0","-100","6861"],"2,38":["31/4","41/4","21/4","-225/2","97959/4"],"2,40":["-6","-18","-4","-224","82228"],"2,42":["-49/2","-89/2","-13/2","-430","526195/2"],"2,44":["-5","-17","-1","-786","792871"],"2,46":["-21/2","-51/2","65/2","-1240","4519099/2"],"3,33":["0","-1/2","-1/2","1","-95/2"],"3,35":["0","0","1","0","0"],"3,39":["3","-6","-6","16","-264"],"3,41":["3/2","-1","-9","-5","2581"],"3,43":["-9","3","9","-54","12549"],"3,45":["-21","4","22","-135","44741"],"3,47":["3/2","31/2","-5/2","-167","279167/2"],"3,49":["-18","6","-18","-351","435441"],"3,51":["0","-4","-22","-520","1273570"],"3,53":["-42","202","66","-1315","3561350"],"4,44":["0","1","0","0","0"],"4,46":["2","6","-2","0","434"],"4,48":["1","5","3","10","1050"],"4,50":["-9","-7","-3","30","4107"],"4,52":["-20","-21","-4","80","15358"],"4,54":["-17/4","57/4","5/4","275/2","222847/4"],"4,56":["-18","-4","1","300","180011"],"4,58":["-21/2","-41/2","7/2","545","1109315/2"],"4,60":["-45","-116","92","956","1595038"]}
rho=(1,2)
def tr(z,m):
 a,n,x,y,d=z;u=a+3*m;K=(u+4)//9
 return u-9*K,n+33*m*m+2*m*d-22*u*K+99*K*K,(x+m)%7,(y+2*m)%7,d+33*m-33*K
def neg(z):
 a,n,x,y,d=z
 return -a,n,-x%7,-y%7,-d
mx={};sg={};G=collections.defaultdict(dict)
def good(z):
 a,n,x,y,d=z
 if not basic(a,n) or (9*n-11*a*a-6*(x*x+y*y))%7 or (9*d-33*a-6*(x+2*y))%7 or (9*d-33*a)**2>198*(9*n-11*a*a):return False
 if a<0:a,n,x,y,d=neg(z)
 if (a,n) in ((3,35),(4,44)):return False
 if (a,n)==(3,33):
  if d<0 or d>33 or (x,y)==rho and 19<d<33 or (x,y)!=rho and d==33:return False
 if (a,n)==(2,22):# h has one positive &34 negative; coclique potential
  if not 0<=d<=16:return False
 return True
for a,n,x,y in stg:
 kk=a,n,x,y
 if (9*n-11*a*a-6*(x*x+y*y))%7:raise ValueError(kk)
 for d in range(-isqrt(33*n),isqrt(33*n)+1):
  z=a,n,x,y,d;ts=[tr(z,m)for m in range(-7,8)]
  if not all(map(good,ts)):continue
  j=min(ts+list(map(neg,ts)),key=lambda z:(9*z[1]-11*z[0]*z[0],z))
  G[kk][d]=mx.setdefault(j,len(mx))
n=len(mx); ni=n+2
WZ=n;PZ=n+1;KZ=n+2;ONE=n+3
es=[]
from functools import reduce
def eq(ro,v=0):
 z=[F(ro.get(j,0))for j in range(n+4)];de=lcm(*(v.denominator for v in z));z=[int(e*de)for e in z];g=gcd(*z)
 if g:es.append([a//g for a in z])
gg=collections.defaultdict(dict)
for kk in stg:
 a,b,x,y=kk;d0,d1=D[kk][:2];dr0,dr1=D[3,33,*rho][:2];q1=F(d1,dr1);q0=d0-q1*dr0
 c1,c2,c3,c4,c5=stock[a,b];row=Counter(G[kk].values());row[WZ]-=c1;row[PZ]-=q0;row[KZ]-=q1;row[ONE]-=49*c4+c5-q1*F(3,2);eq(row)
 for ip,j in G[kk].items():gg[a,b].setdefault(ip,[]).append(j)
eq({G[3,33,*rho][33]:1,ONE:-1})
print('COSTS',len(mx),sum(len(x)for x in G.values()),len(es),flush=True)
def scalea(a,b):
 return 1 if (9*b-11*a*a)%7==0 else 8
for de in range(0,18,2):
 for fr in fourier(42,de):
  row=Counter()
  for h,sec,m in [(h,'G',fr[h])for h in range(22)if fr[h]]+[(7*h,'C',fr[22+h])for h in range(4)if fr[22+h]]:
   for a,tt in [(0,2*h),(3,2*h+11)]:
    if (a,tt)not in stock or sec=='C'and (9*tt-11*a*a)%7:continue
    for ip,ivs in gg[a,tt].items():
     c=m*(1+(a!=0))*hp(de,9*ip-33*a,3564*h,44)
     for j in ivs:row[j]+=c
  eq(row)
import io,base64,tarfile
import hashlib
archive=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(archive).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b'
T=tarfile.open(fileobj=io.BytesIO(archive))
def src(n):return T.extractfile(next(q for q in T.getnames() if q.endswith('/'+n))).read().decode()
sc=src('short_shell_moments.py');sc=sc[sc.index('GRAM ='):sc.index('def moment_rows')]; from itertools import combinations_with_replacement
exec(sc)
sc=src('higher_moments.py');exec(sc[sc.index('def projections('):sc.index('def root_projections')])
sc=src('hoff-source.py');exec(sc[sc.index('def harmonic_formula('):sc.index('def cumul(')])
sd=[None,*SHIFTS];tab={(sh,n0):projections(sh,n0)for sh in sd for n0 in (1,2,3)}

def hr(sh,n0,h,X,de):
 vec=Counter();v2=12474*X**2+9*dot(h,times(GRAM,h));scale=3 if sh is None else 1
 for (a,t),wl in tab[sh,n0].items():
  bs=gg.get((a,t))
  if not bs:continue
  wg=Counter(scale*dot(w,h)for w in wl)
  for k,js in bs.items():
   ip=(9*k-33*a)*X
   co=F((1+(a!=0))*sum(w*harmonic(de,ip+z,v2,2*n0)for z,w in wg.items()),scalea(a,t))
   for j in js:vec[j]+=co
 return vec
dirs=[(0,0,0,0),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2)]
for de in (2,4,6,8,10,14):
 for X in (1,2,3):
  for sh,h in product(sd,dirs):
   v,w,z=[hr(sh,n0,h,X,de) for n0 in (1,2,3)]
   if de==2:
    eq({i:48*v[i]+w[i] for i in set(v)|set(w)})
    eq({i:195804*v[i]+z[i] for i in set(v)|set(z)})
   else:
    A,B={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de]
    eq({i:z[i]-A*v[i]-B*w[i] for i in set(v)|set(w)|set(z)})
print('ALLROWS',n,len(es),flush=True)

import numpy as np

import collections,numpy as np
def anti(x):return min(x,tuple((-r)%7 for r in x))
GS=[((i,j),((-t*j)%7,(t*i)%7))for i,j in product(range(7),repeat=2)if (i*i+j*j)%7==1 for t in(1,-1)]
def phaseN(w,scale,g,a,kk):
 x=tuple((w[i]+5*w[i+1])*pow(scale,-1,7)%7 for i in(0,2));v=tuple(t%7 for t in times(g,x))
 if a:return v,1
 if v==(0,0):return v,int(kk%2==0)
 return anti(v),1 if kk%2==0 or v==anti(v)else -1

from math import comb
def derRows(k):
 srv=[(a,n,x,y)for a,n,x,y in stg if (a or ((x,y)==anti((x,y))and ((x,y)!=(0,0)or k%2==0))) and (a,n)not in ((3,35),(4,44))];I={z:i for i,z in enumerate(srv)}
 q=1000003;bs={};rrs=[]
 def put(A0):
  if not A0:return
  gg=gcd(*A0.values())
  if not gg:return
  rr=np.zeros(len(srv),dtype=object)
  for j,c in A0.items():rr[j]=c//gg
  v=np.array(rr%q,dtype=np.int64)
  for j in sorted(bs):
   if v[j]:v=(v-int(v[j])*bs[j])%q
  nz=np.flatnonzero(v)
  if len(nz):j=int(nz[0]);bs[j]=v*pow(int(v[j]),-1,q)%q;rrs.append(rr)
 @cache
 def coef(de,x,n,v2):return sum(c*comb(de-2*j,k)*x**(de-2*j-k)*(2*n*v2)**j for j,c in enumerate(harmonic_formula(de)) if de>=2*j+k)
 HH=[tuple(int(i==j) for i in range(4))for j in range(4)]+[(1,2,3,1),(1,-1,1,-2),(2,-1,1,2),(0,1,0,1),(1,0,1,0),(1,1,-1,-1)]
 maps={}
 for sh in sd:
  sc=1 if sh is None else 3
  for nn in(1,2,3):
   L=[]
   for (a,t),ww in tab[sh,nn].items():
    if (a,t)not in stock or (a,t)in ((3,35),(4,44)):continue
    for w in ww:
     cells=[]
     for g in GS:
      ph,sig=phaseN(w,sc,g,a,k);cells.append((I[a,t,*ph]if sig else -1,sig*(1+(a!=0))))
     L.append((w,cells))
   maps[sh,nn]=L
 for de in(2,4,6,8,10,14):
  if de<k:continue
  for sh in sd:
   sc=1 if sh is None else 3
   for hh in HH:
    vs=9*dot(hh,times(GRAM,hh));T0=[[]for _ in GS]
    for nn in(1,2,3):
     rr=[Counter()for _ in GS]
     for w,aa in maps[sh,nn]:
      z=coef(de,3*dot(w,hh)//sc,nn,vs)
      if not z:continue
      for wv,(j,sig)in zip(rr,aa):
       if sig:wv[j]+=sig*z
     for rr0,rr1 in zip(T0,rr):rr0.append(rr1)
    combos=[(48,1,0),(195804,0,1)]if de==2 else [{4:(-151740,-192,1),6:(99180,552,1),8:(-50220,-432,1),10:(22140,312,1),14:(2700,72,1)}[de]]
    for lr in T0:
     for ww in combos:
      ro=Counter()
      for c,rr in zip(ww,lr):
       if c:
        for j,v in rr.items():ro[j]+=c*v
      put(ro)
 iprow={}
 for s in srv:
  a,t,x,y=s;v2=198*(9*t-11*a*a)
  iprow[s]=[(j,hp(k,9*ip-33*a,v2,44))for ip,j in G[s].items()]
 for row in rrs:
  ro=Counter()
  for s,c in zip(srv,row):
   if c:
    for j,v in iprow[s]:ro[j]+=int(c)*v
  eq(ro)
 print('DERX',k,len(srv),len(rrs),'rows',len(es),flush=True)

for k in (1,2,3,4):derRows(k)
nr=n;nc=n+4;AA=np.array(es,dtype=object);avv={k:float(sum(q*z for q,z in zip(u,[570,0,0,49,1]))) for k,u in stock.items()}
top=[1e80]*nr
for (a,b,x,y),slots in G.items():
 for i,j in slots.items():top[j]=min(top[j],avv[a,b])
pcols=sorted(range(nr),key=lambda o:(-top[o],o))+list(range(nr,nc));rs=AA[:,pcols]
rsAll=rs
rowIDs=None
def rrmod(P):
 global rowIDs
 I=np.arange(len(rs))
 mod=np.array(rs%P,dtype=np.int64);r=0;piv=[]
 for i in range(nc):
  js=np.flatnonzero(mod[r:,i])
  if not len(js):continue
  j=int(js[0])+r;I[[r,j]]=I[[j,r]];mod[[r,j]]=mod[[j,r]];mod[r]=mod[r]*pow(int(mod[r,i]),-1,P)%P
  keep=mod[r].copy();mod=(mod-mod[:,i,None]*keep[None,:])%P;mod[r]=keep;piv.append(i);r+=1
 rowIDs=I[:r];return mod[:r],piv
ALL=None;MD=1
for P in list(sm.primerange(1000000,1001000))[:4]:
 ar,pi=rrmod(P)
 if ALL is None:
  ALL=ar.copy();MD=P;piv=pi;rs=rsAll[rowIDs,:];print("BOOT",rs.shape,"free",nc-len(piv),flush=True);continue
 assert piv==pi
 aa=np.array(ALL%P,dtype=np.int64);kk=((ar-aa)*pow(MD,-1,P))%P
 if MD>1000000000000000:ALL=ALL.astype(object)
 ALL+=kk.astype(ALL.dtype)*MD;MD*=P
 print('PRIME',P,len(pi),flush=True)
free=[i for i in range(nc)if i not in piv];ALL=ALL[:,free]
lim=isqrt(MD//2)
@cache
def recon(q):
 q=int(q)
 if not q:return F(0)
 r,rr,s,ss=MD,q,0,1
 while rr>lim:
  z=r//rr;r,rr=rr,r-z*rr;s,ss=ss,s-z*ss
 if not ss or abs(ss)>lim or gcd(rr,ss)!=1:return None
 return F(rr,ss)
re=np.array([recon(x)for x in ALL.ravel()],dtype=object).reshape(ALL.shape)
print('REC',re.shape,'missing',sum(x is None for x in re.ravel()),'maxlift',max(max(abs(x.numerator),x.denominator)for x in re.ravel()if x is not None),flush=True)
assert not any(x is None for x in re.ravel())
for j,ff in enumerate(free):
 vv=re[:,j];dd=lcm(*(x.denominator for x in vv));coeff=np.array([int(x*dd)for x in vv],dtype=object);bb=rsAll[:,piv]@coeff-rsAll[:,ff]*dd
 assert not any(bb),(j,pcols[ff],max(abs(x)for x in bb)); 
 if j%40==0: print('CHECKED',j,flush=True)
print('EXACT-RREF',len(piv),len(free),flush=True)

srcp=[pcols[i]for i in piv];srcf=[pcols[i]for i in free[:-4]];assert [pcols[i]for i in free[-4:]]==list(range(nr,nr+4))
Mat=np.zeros((nr,len(srcf)+4),dtype=object);Mat[srcp,:]=-re
for i,j in enumerate(srcf):Mat[j,i]=1

out=[[],srcf,[],[[list(k),list(v.items())]for k,v in sorted(G.items())]];den0,_,rows0,_=out
for r in Mat:
 dd=lcm(*(F(v).denominator for v in r));den0.append(dd);rows0.append([[j,int(dd*v)] for j,v in enumerate(r) if v])
assert (len(es),len(piv),len(srcf),nr)==(1615,802,48,850)
want=Path(sys.argv[4]).read_text().strip();got=base64.b64encode(zlib.compress(json.dumps(out,separators=(',',':')).encode(),9)).decode();assert json.loads(zlib.decompress(base64.b64decode(want)))==json.loads(json.dumps(out))
print('VERIFIED exact 333 chart:',nr,len(piv),len(srcf))
