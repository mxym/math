"""Exact dual replay; Python standard library, immutable input data only."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from itertools import product,combinations_with_replacement
from collections import defaultdict
import ast,json,gzip,hashlib,sys
class V(tuple):
 def __add__(s,b):
  if b==0:return s
  return V(x+y for x,y in zip(s,b))
 __radd__=__add__
 def __neg__(s):return V(-x for x in s)
 def __sub__(s,b):return s+(-b)
 def __mul__(s,f):return V(F(f)*x for x in s)
 __rmul__=__mul__
 def __truediv__(s,f):return s*(F(1)/f)
@lru_cache(None)
def cf(x):return F(x)
def read(n,h):
 b=gzip.decompress((Path(sys.argv[1])/n).read_bytes());assert hashlib.sha256(b).hexdigest()==h;return json.loads(b)
at=read("atlas.json.gz","a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459")
un=read("unres.json.gz","cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7")
assert all(t['name'].startswith('GLOBAL-')for t in un)
tri=[k for k in combinations_with_replacement([16,*range(20,41,2)],3)if sum(k)==72]
cats=[(k,j)for k in tri for j in range(k.count(28)+1)]
ts=[0,1,2,3,4,5,6,7,8,10]
names=[('a',t)for t in ts]+[('c',t)for t in (3,4,10)]+cats+['P26']
M=138+len(names)
def lift(g):return V([cf(x)if x else F(0)for x in g[:-1]]+[F(0)]*len(names)+[F(g[-1])])
def basis(i):return V(F(i==j)for j in range(M))
o=basis(M-1)
na={k:lift(at['native'][k])for k in ['G016','G018','G020','G014','G024','G026','G028','G333','G335','G337','C028']}
ie=dict(at['ie'])
look=[{},{}]
for dd in un:
 for pos,col in enumerate(['i','e']):
  for lab,atoms,weight in dd[col]:
   if lab[0]=='color':look[pos][str(lab)]=atoms
nv={k:basis(137+i)for i,k in enumerate(names)}
a={i:nv['a',i]for i in ts};c={i:nv['c',i]for i in [3,4,10]};N=na['G018']/2
L={i:na['G%03d'%i]/2 for i in (16,18,20,24,26,28)}
L[22]=8*N-28294*o-(7*na['G014']+7*na['G020']+na['G024'])/4-na['G333']-na['G335']/2+L[16]+L[26]/2+na['G337']/2
T0=nv[(20,24,28),1];T1=nv[(20,24,28),0];U0=nv[(22,22,28),1];U1=nv[(22,22,28),0]
X=nv[(16,24,32),0];Y=nv[(22,24,26),0];W=nv[(16,22,34),0];P=nv['P26']
A=nv[(20,26,26),0];V26=nv[(16,26,30),0]; H0=na['C028']/2;H1=L[28]-H0
z0=sum(j*nv[(16,28,28),j]for j in range(3));z1=sum((2-j)*nv[(16,28,28),j]for j in range(3))
X0=(2,0,0,0,0,0)
def dot(x,y):return sum(i*j for i,j in zip(x,y))%7
@lru_cache(None)
def reps():
 ys={'same+':X0,'same-':tuple(-a%7 for a in X0)}
 for y in product(range(7),repeat=6):
  if any(y[1:])and dot(y,y)==4:ys.setdefault(dot(X0,y),y)
  if len(ys)==9:break
 assert len(ys)==9
 return ys
@lru_cache(None)
def scan(ix):
 y=reps()[ix];p={(0,0,0):1}
 for xk,yk in zip(X0,y):
  w=defaultdict(int)
  for (z,a,b),nn in p.items():
   for j in range(7):w[(z+j*j)%7,(a+xk*j)%7,(b+yk*j)%7]+=nn
  p=w
 assert sum(p.values())==7**6
 return p
from collections import defaultdict
from functools import lru_cache
from itertools import product
from fractions import Fraction as F
xf=(1,1,1,2,0);zf=(0,)*5
def df(x,y):return sum(a*b for a,b in zip(x,y))%7
@lru_cache(None)
def cs16():
 r={'00':(zf,zf),'01':(zf,xf)}
 for k in (1,2,3):r['p'+str(k)]=(xf,tuple(k*a%7 for a in xf))
 for y in product(range(7),repeat=5):
  if not any(y) or df(y,y)!=0 or any(y==tuple(k*a%7 for a in xf) for k in range(7)):continue
  h=df(xf,y)
  if h not in r:r[h]=(xf,y)
  if all(k in r for k in range(7)):break
 assert len(r)==12
 out={}
 for k,(x,y) in r.items():
  d={(0,0,0):1}
  for xi,yi in zip(x,y):
   m=defaultdict(int)
   for (z,a,b),nn in d.items():
    for j in range(7):m[(z+j*j)%7,(a+xi*j)%7,(b+yi*j)%7]+=nn
   d=m
  assert sum(d.values())==7**5;out[k]=d
 return out
@lru_cache(None)
def ph16(h,lev,w):
 odd=lev%2
 def f(t):return 0 if odd and t==0 else(-1 if odd and t>3 else 1)*w[min(t,7-t)-odd]
 return {k:sum(nn*f(a)*f(b)for (z,a,b),nn in d.items()if z==h)for k,d in cs16().items()}
def hr16(t,d):
 x=F(t,14)
 return [F(1),x,(43*x*x-1)/42,(45*x**3-3*x)/42,(47*45*x**4-6*45*x*x+3)/(44*42)][d]

def singular16(k):
 lev,h,w=ast.literal_eval(k[6:]);ph=ph16(h,lev,w)
 d=ph['p1']*a[10]+(ph['00']-ph['p1'])*c[10]
 for j in range(3):
  vals=[ph['00']] if j==2 else [ph['p1']] if j==1 else [ph[0],ph['01'],ph['p2'],ph['p3']]
  d+=2*max(hr16(0,lev)*z for z in vals)*nv[(16,28,28),j]
 for tr,t,m in [((16,16,40),6,2),((16,20,36),4,1),((16,22,34),3,1),((16,24,32),2,1),((16,26,30),1,1)]:
  d+=2*m*hr16(t,lev)*ph[t]*nv[tr,0]
 return d

def rule(k):
 D,Fc=LIMIT
 from math import comb
 wb=nv[(16,16,40),0]
 if k=='cubeX':return D*L[24]+3*comb(D,3)*o-X
 if k=='cube20':return D*L[20]+22*wb-nv[(16,20,36),0]
 if k=='cubeCouple':return D*L[24]+D*L[20]/4+11*wb/2-X-nv[(16,20,36),0]/4
 if k.startswith('cubeindividual'):
  q=int(k[14:]);cap=1
  while comb(cap+1,2)<=(D-1)//(2 if q==24 else 1):cap+=1
  return cap*D*L[q]-nv[(16,q,56-q),0]
 if k=='L20lo':return L[20]-800*o
 if k=='L20hi':return 800*o-L[20]
 if k=='star1640':return F(D-1,2)*L[16]-wb
 if k=='star2626':return F(Fc-1,2)*L[26]-A
 if k=='star2020':return F(799,2)*L[20]-nv[(20,20,32),0]
 if k.startswith('star16/'):
  u=int(k[7:]);return D*L[u]-nv[(16,u,56-u),0]
 if k.startswith('star26/'):
  u=int(k[7:]);return Fc*L[u]-nv[tuple(sorted((u,26,46-u))),0]
 cap16=min(27,20+D);cap24=20+D+Fc+6*(Fc//2)
 from math import isqrt
 cap26=(77+isqrt(5929+112*D))//4
 def pairs(q):return sum(t.count(q)*nv[t,j]for t,j in cats if q in t)
 if k=='privateSix':return 21*L[16]+2*wb-a[10]
 if k=='ownerCap':return cap16*L[16]-a[10]
 if k=='all16x2':return (cap16-1)*a[10]-2*pairs(16)
 if k=='shared16x2':return 20*a[10]+2*cap16*wb-2*pairs(16)
 if k=='n26cap':return cap26*L[26]-a[5]
 if k=='026maxpair':return (cap26-1)*a[5]-2*pairs(26)
 if k=='026avgpair':return F(75,2)*a[5]+7*V26-2*pairs(26)
 if k=='n24cap':return cap24*L[24]-a[6]
 if k=='024maxpair':return (cap24-1)*a[6]-2*pairs(24)
 if k=='024avgpair':return 19*a[6]+cap24*(X+Y+8*P)-2*pairs(24)
 if k=='022avgpair':return 48*a[7]+196*U0+7*Y-2*pairs(22)
 if k.startswith('src16/'):
  t=k[6:]
  if t=='nat4':return D*c[4]-2*z0
  if t=='non4':return D*(a[4]-c[4])-2*z1
  t=int(t);z=(D-int(t==10))*a[t]
  for cc in cats:
   tr,ni=cc
   if 16 not in tr:continue
   rem=list(tr);rem.remove(16);z-=2*tr.count(16)*sum(abs(36-u)==2*t for u in rem)*nv[cc]
  return z
 if k.startswith('nat16/'):
  p=int(k[6:]);return 2*nv[(16,28,28),2]-(2*p-1)*c[10]+p*p*L[16]
 if k=='halfNativeUpper':return 42*c[10]-2*nv[(16,28,28),2]
 if k=='native16rank':return 43*L[16]-c[10]
 if k.startswith("full16"):return singular16(k)
 if k in ie:
  assert k.startswith(("atom","nonneg(","compat(","mark((","('comp'","('mark2'","('triWminusC'"));return lift(ie[k])
 if k in look[0]:return sum(F(z)*lift(ie['atom'+n])for n,z in look[0][k].items())
 if k in [str(nm)for nm in names]:return nv[next(nm for nm in names if str(nm)==k)]
 if k.startswith('z('):
  lev,sig,w=ast.literal_eval(k[1:]);odd=lev%2
  def f(s):return 0 if odd and s==0 else (-1 if odd and s>3 else 1)*w[min(s,7-s)-odd]
  def h(t):return [F(1),F(t,18),(44*F(t,18)**2-1)/43][lev]
  ph={s:sum(n*f(i)*f(j)for (z,i,j),n in scan(s).items()if z==sig)for s in reps()}
  return N*ph['same+']+sum(2*h(t)*ph[t%7]*a[t]for t in ts)+sum(2*h(t)*(ph[p]-ph[t%7])*c[t]for t,p in [(3,'same-'),(4,'same+'),(10,'same-')])
 if k.startswith('pn'):
  n=int(k[2:]);return 2*sum(a.values())-(2*n-1)*N+n*n*o
 if k.startswith(('mass(','kernel(','paid(','real2','tight22/','tight26/')):
  if k.startswith('real2'):q=int(k[5:]);p=0
  elif k.startswith('tight'):q,p=map(int,k[5:].split('/'))
  else:q,p=ast.literal_eval(k[k.index('('):])
  E=a[(36-q)//2];g=F(18)-F(q,4)
  eff=[]
  for kl in cats:
   t,m=kl;sm=t.count(q)
   if not sm:continue
   u=list(t);u.remove(q);eff.append((nv[kl],sm,F(u[1]-u[0],4),m>0 and 28 in u))
  if k.startswith('mass'):return E+sum(2*x*s for x,s,t,n in eff)-2*p*E+p*p*L[q]
  if k.startswith('real2'):return E+sum(2*x*s*(43*(t/g)**2-1)/42 for x,s,t,n in eff)
  if k.startswith('paid'):
   cap=38 if q==22 else 12; Aeq=E+(4*U0 if q==22 else 2*T0);pen=W+Y if q==22 else X+Y+8*P
   return cap*Aeq-2*p*(E-pen)+p*p*L[q]
  if k.startswith('tight22'):return 49*(a[7]+4*U0)+7*Y-2*p*a[7]+p*p*L[22]
  if k.startswith('tight26'):return F(77,2)*a[5]+7*V26-2*p*a[5]+p*p*L[26]
  sq=[[F(-1,24),F(17,192),F(-1,24),F(-1,24)],[F(1,12),F(-1,48),F(-1,24),F(1,48)]]
  ns=[[F(-2,25),F(1,50),F(1,25),F(-1,50)],[F(1,25),F(-3,25),F(1,25),F(1,25)]]
  for t in [F(-140,99),F(140,99)]:
   sq.append([(-1+t)/24,-F(1,48),F(1,24)+t/48,-t/24]);ns.append([(1+t)/25,F(1,50),(-2+t)/50,-t/25])
  kr=(ns if q==26 else sq)[p]
  def kern(t,n):
   if n:return 1
   h=(t/g);h=h.numerator*pow(h.denominator,-1,7)%7;return kr[min(h,7-h)]
  return E+sum(2*x*s*kern(t,n)for x,s,t,n in eff)
 D,Fc=LIMIT
 rules={'budget16':D*o-L[16],'budget26':Fc*o-L[26],'a10match':D*N/2-a[10],
 'a5match':Fc*N/2-a[5],'Pmax':max(0,Fc-1)*L[26]/2-P,'Y2P':Fc*L[24]-Y-2*P,
 'X3':3*D*L[24]-X,'w1':D*L[22]-W,'zlim0':D*H0-z0,'zlim1':D*H1-z1,
 'z0T':21*H0+F(D+11,2)*z0-T0-U0,'z1T':15*H1+F(D+11,2)*z1-T1,
 'cnMore':6*H0+(T0+U0)/21+z0-c[4],'a4non':34*H1/7+T1/7+z1-a[4]+c[4],
 'r16r16':6*max(0,D-1)*L[16]-nv[(16,16,40),0],
 'r16q20':4*D*L[20]-nv[(16,20,36),0],'r16q26':D*L[26]-V26,
 'q26q26':max(0,Fc-1)*L[26]/2-A,'degree26':38*L[26]-a[5],
 'inc26':37*a[5]-2*V26-4*A-2*Y,'nn022':L[22],'paid20':20*L[24]+X+Y+8*P-a[6]}
 if k.startswith('nonco'):
  j=int(k[5:]);return a[j]-c[j]
 return rules[k]
def eq(k):
 assert k in look[1]
 return sum(F(z)*lift(ie['atom'+n])for n,z in look[1][k].items())

if __name__=="__main__":
 import base64,zlib
 dat=json.loads(zlib.decompress(base64.b64decode(Path(__file__).with_name("price.b64").read_bytes())))
 assert M==169 and len(dat)==4 and len(tri)==13
 for i,(s,pos,e) in enumerate(dat):
  d=i+2;LIMIT=(d,d);lb=F(s)
  p={k:F(z)for k,z in pos}; assert len(p)==len(pos) and all(x>0 for x in p.values())
  assert len(set(k for k,_ in e))==len(e)
  assert sum(z*rule(k)for k,z in p.items())+sum(F(z)*eq(k)for k,z in e)==na['G337']-lb*o
  assert (len(p),len(e))==[(70,52),(71,20),(68,52),(67,50)][i]
  assert [7705,5660,3511,1072][i]<lb<[7706,5661,3512,1073][i]
  print('PASS',d,'full',M,'coordinates,',len(p),'positive rows,',len(e),'equalities; B >=',lb,'so integer B >=',-(-lb.numerator//lb.denominator))
