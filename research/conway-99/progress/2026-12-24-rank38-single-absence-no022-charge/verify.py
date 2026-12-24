from fractions import Fraction as F
from functools import lru_cache
import gzip,json,hashlib,sys
from pathlib import Path
@lru_cache(None)
def cv(s):return F(s)
def vec(a):return tuple(cv(x) if x else F(0) for x in a)
def ax(a,x,b,y):return tuple(a*i+b*j for i,j in zip(x,y))
def sc(a,x):return tuple(a*i for i in x)
def read(path,h):
 z=gzip.open(path).read();assert hashlib.sha256(z).hexdigest()==h;return json.loads(z)
def rows(A,B):
 na={k:vec(v)for k,v in A["native"].items()};ie={k:vec(v)for k,v in A["ie"]}
 U=dict(ie);E={k:na[k]for k in ('G016','G026','G337')}
 for t in B:
  for k,G in [('i',U),('e',E)]:
   for ix,(lab,D,ww) in enumerate(t[k]):
    if lab[0]!='color':continue
    nm=str(lab)
    if nm not in G:
     G[nm]=tuple(sum(cv(a)*ie['atom'+s][j]for s,a in D.items())for j in range(138))
 return na,U,E
from itertools import product
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
X=(2,0,0,0,0,0)
def Q(x):return sum(i*i for i in x)%7
def D(x,y):return sum(a*b for a,b in zip(x,y))%7
@lru_cache(None)
def reps():
 ys={'same+':X,'same-':tuple(-a%7 for a in X)}
 for y in product(range(7),repeat=6):
  if any(y[1:]) and Q(y)==4:ys.setdefault(D(X,y),y)
  if len(ys)==9:break
 assert len(ys)==9
 return ys
@lru_cache(None)
def scan(ix):
 y=reps()[ix];s={(0,0,0):1}
 for xk,yk in zip(X,y):
  w=defaultdict(int)
  for (z,a,b),num in s.items():
   for j in range(7):w[(z+j*j)%7,(a+xk*j)%7,(b+yk*j)%7]+=num
  s=w
 assert sum(s.values())==7**6
 return s
def anglephi(sig,level,v):
 odd=level%2
 def f(s):return 0 if odd and not s else (-1 if odd and s>3 else 1)*v[min(s,7-s)-odd]
 return {c:sum(n*f(a)*f(b) for (z,a,b),n in scan(c).items() if z==sig)for c in reps()}

from itertools import combinations_with_replacement as cwr
class Z(tuple):
 def __mul__(self,z):return Z(z*t for t in self)
 __rmul__=__mul__
 def __add__(self,v):return self if v==0 else Z(a+b for a,b in zip(self,v))
 __radd__=__add__
 def __neg__(self):return self*(-1)
 def __sub__(self,v):return self+(-v)
 def __truediv__(self,w):return self*F(1,w)
def cone(path,missing,lam,ban26):
 raw,rr,kk=rows(read(path/'atlas.json.gz','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'),read(path/'unres.json.gz','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7'))
 miss=({26,missing} if ban26 else {missing})
 ts=[j for j in [0,1,2,3,4,5,6,7,8,10] if 36-2*j not in miss]
 tt=[j for j in [0,1,2,3,4,5,6,8]if 32-2*j not in miss]
 tx=[0,1,2,3,4,5,6,7,8,10]
 cats=[(r,k)for r in cwr([16,*range(20,42,2)],3)if sum(r)==72 and not set(r)&miss and r!=(16,16,40)for k in range(1+r.count(28))]
 nm=[('a',i)for i in ts]+[('t',i)for i in tt]+[('x',i)for i in tx]+cats+[('c',4),('b',2),('b',5)]
 def lift(u):return Z([*u[:-1],*[F(0)]*len(nm),u[-1]])
 dim=138+len(nm);o=Z([F(0)]*(dim-1)+[F(1)]);zz=o*0
 ar={k:lift(v)for k,v in raw.items()};R={str(k):lift(v)for k,v in rr.items()if str(k).startswith(('atom','nonneg(','compat(','mark((',"('comp'","('mark2'","('triWminusC'","['color'"))};K={str(k):lift(v)for k,v in kk.items()if k not in ['G337','G016','G026']}
 vs={k:Z(int(j==137+i)for j in range(dim))for i,k in enumerate(nm)}
 for k,z in vs.items():R[str(k)]=z
 D=ar['G016']/2;N=ar['G018']/2;L={i:ar['G%03d'%i]/2 for i in [16,18,20,24,26,28]}
 L[22]=8*N-28294*o-(7*ar['G014']+7*ar['G020']+ar['G024'])/4-ar['G333']-ar['G335']/2+D+L[26]/2+ar['G337']/2
 for i in miss:K['absent%d'%i]=L[i]
 a={t:vs['a',t]for t in ts}; b={t:vs['t',t]for t in tt}; x={t:vs['x',t]for t in tx}
 C0=ar['C028']/2;C1=L[28]-C0;E=a[10]
 R['E10']=(17 if missing==20 or ban26 else 19)*D-E
 for q in [20,22,24,26,28,30,32,34,36]:
  if q in miss or (36-q)//2 not in a:continue
  reds=sum(tr.count(q)*vs[tr,k]for tr,k in cats if 16 in tr and q in tr);others=sum(tr.count(q)*vs[tr,k]for tr,k in cats if 16 not in tr and q in tr);e=(2 if q==36 else 1)*a[(36-q)//2];R['degree'+str(q)]=6*e-reds;R['redK4'+str(q)]=e+2*others-reds
  if (q,missing) in [(26,20),(30,24)]:R['redNoTri'+str(q)]=e+2*others-2*reds
  if q in L:
   R['red3coat'+str(q)]=3*L[q]+others-e
   for nn in range(1,401,8):R['redK4tan/%d/%d'%(q,nn)]=6*others+(3-2*nn)*e+nn*nn*L[q]
  if q==24:R['redK3']=e+2*others-2*reds;R['redP24']=2*L[q]+others-e
  if q==22:R['redP22']=2*L[q]+others+b[5]-e
 R['all16pairs']=(16 if missing==20 or ban26 else 18)*E-2*sum(tr.count(16)*vs[tr,k]for tr,k in cats)
 for q,theta in [(20,F(25,4)),(22,F(63,10)),(24,F(63,10))]:
  if q in miss:continue
  Aq=18-F(q,4);e0=a[(36-q)//2];moment=(Aq*Aq-theta)*e0
  for tr,j in cats:
   if q not in tr:continue
   rem=list(tr);rem.remove(q); yy=F(rem[1]-rem[0],4);moment+=2*tr.count(q)*(yy*yy-theta)*vs[tr,j]
  R['site2/'+str(q)]=moment
 R['shadow']=D-b[8];R['nonneg22']=L[22]
 R['capD']=1732*o-D
 for j in tt:
  if j in (2,3,4,5,6):R['sid'+str(j)]=L[32-2*j]-b[j]
 for j in range(100,20001,100):R['norm18/'+str(j)]=2*sum(a.values())-(2*j-1)*N+j*j*o
 for j in range(0,1741,20):R['norm16/'+str(j)]=2*sum(b.values())-(2*j-1)*D+j*j*o
 sq=[[F(-1,24),F(17,192),F(-1,24),F(-1,24)],[F(1,12),F(-1,48),F(-1,24),F(1,48)]]
 for p in [F(-140,99),F(140,99)]:sq.append([(-1+p)/24,-F(1,48),F(1,24)+p/48,-p/24])
 for q in [20,24]:
  if q in miss:continue
  Eff=[]
  for tr,k in cats:
   if q not in tr:continue
   rem=list(tr);rem.remove(q)
   Eff.append((vs[tr,k],tr.count(q),F(rem[1]-rem[0],4),k>0 and 28 in rem))
  e=a[(36-q)//2]
  for n in range(1,350,2):R['mass%d/%d'%(q,n)]=sum(2*s*z for z,s,t,nat in Eff)+(1-2*n)*e+n*n*L[q]
  for ii,kr in enumerate(sq):
   r=e
   for z,s,t,nat in Eff:
    z0=t/(18-F(q,4));u=(z0.numerator*pow(z0.denominator,-1,7))%7
    r+=2*s*z*(1 if nat else kr[min(u,7-u)])
   R['local%d/%d'%(q,ii)]=r
 def G(k,s,v,t):
  if k==2:return t*t-F(s*v,44)
  assert k==4;return t**4-F(6,48)*s*v*t*t+F(3,48*46)*(s*v)**2
 def block(k,s,v,jj,no,B=0):
  out=(G(k,s,v,s)-B)*no
  for t,u in jj.items():out+=(2 if s==v else 1)*(G(k,s,v,t)-B)*u
  return out
 MM=block(2,16,16,b,D);YY=block(2,18,18,a,N);XX=block(2,16,18,x,zz)
 for u in [-8,-2,F(-1,2),F(-1,8),F(1,8),F(1,2),2,8]:R['pair2/'+str(u)]=MM+2*u*XX+u*u*YY
 R['anchor4']=block(4,18,18,a,N,F(603729,17825))
 c4=vs['c',4];cb2=vs['b',2];cb5=vs['b',5]
 R['c4max']=a[4]-c4;R['b2max']=b[2]-cb2;R['b5max']=b[5]-cb5
 R['b2native']=C0-cb2;R['b2non']=C1-b[2]+cb2
 T0=vs.get(((20,24,28),1),zz);T1=vs.get(((20,24,28),0),zz)
 U0=vs[((22,22,28),1)];U1=vs[((22,22,28),0)]
 z0=sum(k*vs[(16,28,28),k]for k in range(3));z1=sum((2-k)*vs[(16,28,28),k]for k in range(3))
 R['nativeCount']=6*C0+(T0+U0)/21+z0-c4
 R['nonnativeCount']=F(34,7)*C1+T1/7+z1-a[4]+c4
 R['rnatZ']=21*C0+F(1743,2)*z0-T0-U0
 for s in (30,32,34,36,38):
  w0=ar["nonneg('W', (0, %d, 0))"%s];w1=ar["nonneg('W', (0, %d, -1))"%s]
  L[s]=F(172*99,396-s)*(4*w0+6*w1)
 R['a3high']=L[30]+vs.get(((20,22,30),0),zz)+vs.get(((16,26,30),0),zz)-a[3]
 R['3a3high']=3*L[30]+vs.get(((20,22,30),0),zz)-a[3]
 R['a2high']=3*L[32]+vs.get(((20,20,32),0),zz)-a[2]
 R['a1high']=3*L[34]-a[1];R['a1far']=L[38]-a[1];R['a0high']=(1 if missing==20 else 3)*L[36]-2*a[0]
 R['FanoH']=2*o-ar['W014']
 A=vs.get(((20,22,30),0),zz)+vs.get(((22,24,26),0),zz);R['mod3q22']=42*L[22]+A-a[7]
 U=sum(tr.count(22)*vs[tr,k]for tr,k in cats if 22 in tr)
 R['mod3pair']=41*a[7]+84*A-2*U
 for q in [20,22,24,28]:
  if q in miss:continue
  U=sum(tr.count(q)*vs[tr,k]for tr,k in cats if q in tr);aq=a[(36-q)//2]
  for j in range(1,290,4):R['allmass'+str((q,j))]=2*U+(1-2*j)*aq+j*j*L[q]
 for j in range(1,290,4):R['gen3'+str(j)]=(42-2*j)*a[7]+84*A+j*j*L[22]
 for degree,w in [(0,(0,2,-1,-1)),(1,(0,1,1))]:
  ph=anglephi(0,degree,w)
  def fx(t,z):return ph[z]*(F(t,16)if degree==1 else 1)
  gr=fx(16,'same+')*D+sum(2*fx(i,(2*i)%7)*z for i,z in b.items())
  for t,cv,sv in [(2,cb2,'same+'),(5,cb5,'same-')]:gr+=2*(fx(t,sv)-fx(t,(2*t)%7))*cv
  R['F16/'+str(degree)]=gr
 K['m8exact']=x[8]-2*a[10];R['maxFano']=N-x[10]

 # Uniform half-split price on unrestricted 026, no charge-unit hypothesis.
 if not ban26:
  q=26;n=(97 if missing==20 else 302);E=a[5];W=sum(tr.count(26)*vs[tr,k]for tr,k in cats if 26 in tr)
  R['26mx']=n*L[q]-E;R['26pairs']=(n-1)*E-2*W
  R['26pairaxis']=1732*L[26]-vs[((16,26,30),0)]
  R['26paint']=2*L[26]+vs.get(((22,24,26),0),zz)-E if missing==20 else 3*L[26]+vs[((20,26,26),0)]-E
  for i in [2,3,4,6,8,10,12,14,16,20,24,32]:
   R['26tan/'+str(i)]=2*W+(1-2*i)*E+i*i*L[26]
 return R,K,ar['G337']+lam*L[26]


def check(path,mis,lam,vals):
 R,K,G=cone(path,mis,lam,not lam);s=G*0;c=[0,0]
 for k,p in vals:
  z=F(p)
  if k in K:s+=z*K[k];c[1]+=1
  else:assert z>0;s+=z*R[k];c[0]+=1
 assert s[:-1]==G[:-1];t=G[-1]-s[-1];n=-((-t.numerator)//t.denominator)
 assert n=={(20,0):4276,(24,0):4276,(20,1):4020,(24,1):3639,(20,10):4276,(24,10):3823}[mis,lam]
 print('PASS',mis,lam,'dimension',len(G),'positive/signed',c,'rational',t,'ceil',n)
if __name__=='__main__':
 p=Path(sys.argv[1])if len(sys.argv)>1 else Path('.');z=json.loads(Path(__file__).with_name('prices.json').read_text())
 for lam in (0,1,10):
  for ms in (20,24):check(p,ms,lam,z[str(ms)+'/'+str(lam)])
