"""Exact M48 / total335=8 / one per sector: h-high genuine 123 <=17.
Usage: python verify.py rank42-one-fano-rich.tar.gz ordinary.log census.py; requires NumPy and SymPy. Source dependencies in README.
"""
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
rho=(1,0)
def tr(z,m):
 a,n,x,y,d=z;u=a+3*m;K=(u+4)//9
 return u-9*K,n+35*m*m+2*m*d-22*u*K+99*K*K,(x+m)%7,y,d+35*m-33*K
def neg(z):
 a,n,x,y,d=z
 return -a,n,-x%7,-y%7,-d
mx={};sg={};G=collections.defaultdict(dict)
def good(z):
 a,n,x,y,d=z
 if not basic(a,n) or (9*n-11*a*a-6*(x*x+y*y))%7 or (9*d-33*a-6*x)%7 or (9*d-33*a)**2>216*(9*n-11*a*a):return False
 if a<0:a,n,x,y,d=neg(z)
 if (a,n) in ((3,33),(4,44)):return False
 if (a,n)==(3,35):
  if (x,y)==rho:return d==35
  if d < -2:return False
 if (a,n)==(2,22):# h has one positive &34 negative; coclique potential
  if not -1<=d<=22:return False
 return True
for a,n,x,y in stg:
 kk=a,n,x,y
 if (9*n-11*a*a-6*(x*x+y*y))%7:raise ValueError(kk)
 for d in range(-isqrt(35*n),isqrt(35*n)+1):
  z=a,n,x,y,d;ts=[tr(z,m)for m in range(-7,8)]
  if not all(map(good,ts)):continue
  j=min(ts+list(map(neg,ts)),key=lambda z:(9*z[1]-11*z[0]*z[0],z))
  G[kk][d]=mx.setdefault(j,len(mx))
n=len(mx); ni=n+2
WZ=n;PZ=n+1;ONE=n+2
es=[]
from functools import reduce
def eq(ro,v=0):
 z=[F(ro.get(j,0))for j in range(n+3)];de=lcm(*(v.denominator for v in z));z=[int(e*de)for e in z];g=gcd(*z)
 if g:es.append([a//g for a in z])
gg=collections.defaultdict(dict)
for kk in stg:
 a,b,x,y=kk;D0=D[kk][0]+D[kk][1]*F(13,22)
 c1,c2,c3,c4,c5=stock[a,b];row=Counter(G[kk].values());row[WZ]-=c1;row[PZ]-=D0;row[ONE]-=c3+48*c4+c5;eq(row)
 for ip,j in G[kk].items():gg[a,b].setdefault(ip,[]).append(j)
eq({G[3,35,*rho][35]:1,ONE:-1})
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
     c=m*(1+(a!=0))*hp(de,9*ip-33*a,3888*h,44)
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
 vec=Counter();v2=13608*X**2+9*dot(h,times(GRAM,h));scale=3 if sh is None else 1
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
 srv=[(a,n,x,y)for a,n,x,y in stg if (a or ((x,y)==anti((x,y))and ((x,y)!=(0,0)or k%2==0))) and (a,n)not in ((3,33),(4,44))];I={z:i for i,z in enumerate(srv)}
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
    if (a,t)not in stock or (a,t)in ((3,33),(4,44)):continue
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
  a,t,x,y=s;v2=216*(9*t-11*a*a)
  iprow[s]=[(j,hp(k,9*ip-33*a,v2,44))for ip,j in G[s].items()]
 for row in rrs:
  ro=Counter()
  for s,c in zip(srv,row):
   if c:
    for j,v in iprow[s]:ro[j]+=int(c)*v
  eq(ro)
 print('DERX',k,len(srv),len(rrs),'rows',len(es),flush=True)

for k in (1,2,3,4):derRows(k)
nr=n;nc=n+3;AA=np.array(es,dtype=object);avv={k:float(sum(q*z for q,z in zip(u,[570,0,1,48,1]))) for k,u in stock.items()}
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

srcp=[pcols[i]for i in piv];srcf=[pcols[i]for i in free[:-3]];assert [pcols[i]for i in free[-3:]]==list(range(nr,nr+3))
Mat=np.zeros((nr,len(srcf)+3),dtype=object);Mat[srcp,:]=-re
for i,j in enumerate(srcf):Mat[j,i]=1

assert (len(es),nr,len(piv),len(srcf))==(1616,925,866,59)
lo=Counter({G[1,23,0,0][-1]:34,G[1,23,0,0][6]:64,G[1,23,0,0][13]:1})
price=[(19, '9/8'), (56, '3/4'), (61, '3/4'), (81, '1/4'), (86, '1/4'), (131, '5/6'), (314, '7/12'), (465, '1/4'), (466, '1/12'), (467, '1/4'), (468, '1/12'), (470, '1/4'), (472, '1/12'), (473, '1/12'), (475, '1/12'), (476, '1/12'), (478, '1/24'), (480, '1/24'), (481, '1/4'), (482, '1/12'), (661, '1/24'), (663, '1/24'), (664, '1'), (665, '7/12'), (666, '1'), (667, '7/12'), (669, '1/3'), (671, '1/3'), (673, '11/24')]
res=Mat[G[1,23,0,0][13]].copy();assert len(price)==len(set(q for q,s in price))==29
for j,s in price:
 wt=F(s);assert wt>0;res+=wt*Mat[j];res[-1]-=wt*lo[j]
assert not any(res[:-1]) and res[-1]==F(221,12)
print('VERIFIED',nr,len(piv),len(srcf),len(price),res[-1], 'native true high at most',int(res[-1])-1)


# Additional finite stock proof, derived from exact 17-price RREF.
assert not any(sum((1 if x*y==0 else -1)*d*Mat[j] for (a,n,x,y),L in G.items() if (a,n)==(3,35) for d,j in L.items()))
fee={j:24*F(s) for j,s in price}
table={}
for (a,n,x,y),L in G.items():
 if (a,n)!=(3,35):continue
 row=[]
 for d,j in L.items():
  if (x,y)==(1,0):
   row.append([d,0,0]);continue
  w=[fee.get(G[2,32,x,y][d-e],F(0)) for e in G[1,23,0,0] if d-e in G[2,32,x,y]]
  assert w
  assert not lo[j] and all(not lo[k] for k in G[2,32,x,y].values())
  row.append([d,int(fee.get(j,F(0))),int(min(w))])
 table[x,y]=sorted(row)
expected={(0,1):[[4,0,2],[11,1,0],[18,0,0]],(0,6):[[4,0,2],[11,1,0],[18,0,0]],(1,0):[[35,0,0]],(2,2):[[3,24,0],[10,14,0],[17,6,0],[24,0,0]],(2,5):[[3,24,0],[10,14,0],[17,6,0],[24,0,0]],(5,2):[[5,0,0],[12,8,0],[19,18,0]],(5,5):[[5,0,0],[12,8,0],[19,18,0]],(6,0):[[1,0,2],[8,11,0],[15,20,0],[22,27,0]]}
assert table==expected,(table,expected)
print('PASS exact signed-sum relation and all phase-price minima',flush=True)

