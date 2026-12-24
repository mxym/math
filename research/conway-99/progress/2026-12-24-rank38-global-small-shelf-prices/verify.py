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
def cone(path,missing,lam):
 raw,rr,kk=rows(read(path/'atlas.json.gz','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'),read(path/'unres.json.gz','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7'))
 miss=set()
 ts=[j for j in [0,1,2,3,4,5,6,7,8,10] if 36-2*j not in miss]
 tt=[j for j in [0,1,2,3,4,5,6,8]if 32-2*j not in miss]
 tx=[0,1,2,3,4,5,6,7,8,10]
 cats=[(r,k)for r in cwr([16,*range(20,42,2)],3)if sum(r)==72 and not set(r)&miss and r!=(16,16,40)for k in range(1+r.count(28))]
 nm=[('a',i)for i in ts]+[('t',i)for i in tt]+[('x',i)for i in tx]+cats+[('c',4),('b',2),('b',5),('c',3),('c',10),('cx',1),('cx',6),('cx',8)]
 obs=[(s,t,d)for d in [16,20,22,24,26,28,30,32,34,36,38,40]for s,t in cwr([14,*range(18,40,2)],2)if s+t+d==68 and (s!=t or s!=18) and (d<32 or s==14)]
 nm += [('obl',tr) for tr in obs]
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
 R['E10']=(17 if missing==20 else 19)*D-E
 for q in [20,22,24,26,28,30,32,34,36]:
  if q in miss or (36-q)//2 not in a:continue
  reds=sum(tr.count(q)*vs[tr,k]for tr,k in cats if 16 in tr and q in tr);others=sum(tr.count(q)*vs[tr,k]for tr,k in cats if 16 not in tr and q in tr);e=(2 if q==36 else 1)*a[(36-q)//2];R['degree'+str(q)]=6*e-reds;R['redK4'+str(q)]=e+2*others-reds
  if (q,missing) in [(26,20),(30,24)]:R['redNoTri'+str(q)]=e+2*others-2*reds
  if q in L:
   R['red3coat'+str(q)]=3*L[q]+others-e
   for nn in range(1,401,8):R['redK4tan/%d/%d'%(q,nn)]=6*others+(3-2*nn)*e+nn*nn*L[q]
  if q==24:R['redK3']=e+2*others-2*reds;R['redP24']=2*L[q]+others-e
  if q==22:R['redP22']=2*L[q]+others+b[5]-e
 R['all16pairs']=(16 if missing==20 else 18)*E-2*sum(tr.count(16)*vs[tr,k]for tr,k in cats)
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
 q=26;n=302;E=a[5];W=sum(tr.count(26)*vs[tr,k]for tr,k in cats if 26 in tr)
 R['26mx']=n*L[q]-E;R['26pairs']=(n-1)*E-2*W
 R['26pairaxis']=1732*L[26]-vs[((16,26,30),0)]
 R['26paint']=3*L[26]+vs[((20,26,26),0)]+vs[((22,24,26),0)]-E
 for i in [2,3,4,6,8,10,12,14,16,20,24,32]:
  R['26tan/'+str(i)]=2*W+(1-2*i)*E+i*i*L[26]
 if FZ:
  K['Fabs']=L[26];K['Es5']=a[5];K['Ts3']=b[3];R['17known']=17*D-a[10];R['17pairs']=16*a[10]-2*sum(tr.count(16)*vs[tr,k]for tr,k in cats if 16 in tr)
  for tr,j in cats:
   if 26 in tr:K['zeroBox'+str((tr,j))]=vs[tr,j]
 if BZ:K['Babs']=ar['G337']
 # full domain: 024/026/028 have bounded nonred half-products; 020 large 3 costs a different actual 020
 for sl,aa,theta,h,red in [(22,F(25,2),F(63,10),F(5,2),F(9,2)),(24,12,F(63,10),2,4),(26,F(23,2),F(529,172),F(3,2),F(7,2)),(28,11,F(121,43),1,3)]:
  n=(aa*aa-h*h+12*(red*red-h*h))//(theta-h*h)
  ei=a[(36-sl)//2];sw=sum(tr.count(sl)*vs[tr,j]for tr,j in cats if sl in tr)
  R['true/eq'+str(sl)]=n*L[sl]-ei;R['true/pairs'+str(sl)]=(n-1)*ei-2*sw
 if ms20 is not None:
  R['20Max']=ms20*o-L[20];n=0
  while F(9,4)*(n+1)**2<=417*(n+1)+10*max(0,ms20-1):n+=1
  sw=sum(tr.count(20)*vs[tr,j]for tr,j in cats if 20 in tr);R['q20all']=n*L[20]-a[8];R['q20pairs']=(n-1)*a[8]-2*sw;R['20twice']=(ms20-1)*L[20]/2-vs[((20,20,32),0)]
 triple40=ar["nonneg('W', (-1, 21, 0))"]
 w0=ar["nonneg('W', (0, 40, 0))"];w1=ar["nonneg('W', (0, 40, -1))"]
 P40=F(172*99,356)*(4*w0+6*w1-10*triple40)-99*344*triple40
 R['maxFanoTotal']=212*o-ar['G014']
 R['h40']=P40+F(105,4)*ar['G014']-a[2]-b[4]-x[3]
 # 40 overlap bound Fano deg≤105, half count with G014 directed
 co=ar["nonneg('C', (-1, 23, 0))"];wo=ar["nonneg('W', (-1, 23, 0))"]
 P0=ar['C042']/2-99*co+4158*o+14*ar['C014']
 P1=(ar['G042']-ar['C042'])/2-99*344*(wo-co)+14*(ar['G014']-ar['C014'])
 ca3=vs['c',3];R['c3ss']=a[3]-ca3
 R['h420']=P0-ca3-cb5;R['h421']=P1-a[3]+ca3-b[5]+cb5-x[4]
 R['h38x']=L[38]-a[1]-b[3]
 R['h38x2']=2*L[38]-x[2]-2*b[3]
 for j in [1,6,8]:R['xcmax'+str(j)]=x[j]-vs['cx',j]
 R['a10cm']=a[10]-vs['c',10]
 # Oblique shared-axis configurations, d type f-f' = x'-x, partner lengths including both marks if tied
 vecs={tr:vs[('obl',tr)]for tr in obs}
 for ss in sorted(set([v for tr in obs for v in tr[:2]])):
  if ss not in L:L[ss]= ar['G014']/2 if ss==14 else N
  e0=(2 if ss==34 else 1)*x[abs(34-ss)//2]
  I0=sum(((s==ss)+(t==ss))*z for (s,t,d),z in vecs.items())
  # Output s charges the same true mixed incidence per line, never another aux population.
  for k in (1,2,3,4,6,8,12,16,24,32,48,64,80,100,150,200,320,500,800,1300):
   R['ox/'+str((ss,k))]=2*I0+(1-2*k)*e0+k*k*L[ss]
  if ss==18:R['odeg']=11*e0-2*I0
 for dd in sorted(set(tr[2]for tr in obs)):
  u=(32-dd)//2;ad=(36-dd)//2;Od=sum(z for (s,t,d),z in vecs.items()if d==dd)
  sa=(2 if dd==36 else 1)*a[abs(ad)];sb=(2 if dd==32 else 1)*b[abs(u)];R['osha'+str(dd)]=sa-Od
  if dd in [16,24,26,28,34,36,38,40]:
   bn={16:(17 if FZ else 19),24:123,26:302,28:119,34:3,36:3,38:1,40:1}[dd];R['oshb'+str(dd)]=bn*sb-Od
  if dd==20 and ms20 is not None:R['o20b']=n*sb-Od
  if dd in (30,32):R['oshb'+str(dd)]=3*sb+vs.get(((20,22,30),0)if dd==30 else ((20,20,32),0),zz)-Od
  if dd>=32:R['oshFano'+str(dd)]=sum(v for (s,t,d),v in vecs.items()if d==dd and s==14)-Od
 for (s,t,d),z in vecs.items():
  if s==t==18:K['false18C4']=z
 if FZ:
  for tr,z in vecs.items():
   if 26 in tr:K['fzobl'+str(tr)]=z
 if assume10:K['x10ban']=x[10]
 R['h421']-=x[10]

 if assume10:
  for tr,z in vecs.items():
   if 14 in tr[:2]:K['nomixF'+str(tr)]=z
  def wbox(tr):return sum((z for kk,z in vs.items()if kk[0]==tr),zz)
  R['shared38']=L[38]-a[1]-b[3]-x[2]
  R['shared36']=L[36]+wbox((16,20,36))-2*a[0]-b[2]-x[1]
  R['shared34']=L[34]+wbox((16,22,34))+vecs.get((18,34,16),zz)-a[1]-b[1]-2*x[0]
  R['shared32']=L[32]+wbox((16,24,32))+wbox((20,20,32))+vecs.get((20,32,16),zz)-a[2]-2*b[0]-x[1]
  R['shared40']=P40-a[2]-b[4]-x[3]
  R['sum32_34']=a[10]-vecs.get((18,34,16),zz)-vecs.get((20,32,16),zz)

 R['marklim']=140*o-ar['G014']
 return R,K,(ar,D,N,a,b,x,vs,L,o),{'N':N,'D':D,'J':L[22],'20':L[20],'24':L[24],'B+20':ar['G337']+L[26]+lam*L[20],'B+24':ar['G337']+L[26]+lam*L[24]}[obj]


if __name__=='__main__':
 root=Path(sys.argv[1]);prices=json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv)>2 else PRICES
 # The collection of relevant rows, not every row in the generated library, is weighted.
 for qq,price in zip([20,24],prices):
  FZ=BZ=assume10=True;ms20=213 if qq==20 else None;obj=str(qq)
  R,K,aux,target=cone(root,0,F(0));ar,D,N,a,b,x,vs,L,one=aux
  non=target*0;ee=target*0;eta=F(0);nr=ne=0;priced={}
  for key,c in price['rows']:
   c=F(c);assert key not in priced;priced[key]=c
   if key in K:
    assert key.startswith("['color'")or key in ('Fabs','Babs'),key
    if key in R:assert K[key]==R[key]
    ee+=c*K[key];ne+=1
   else:
    assert key in R and c>0,key
    non+=c*R[key];nr+=1
  v=F(price['value'])
  assert non+ee==target-v*one
  assert (nr,ne,len(target))==({20:(83,55,221),24:(87,40,221)}[qq])
  # Scope restoration. Remove two nonzero physical forms from the equalities,
  # use the paid 016-occupancy excess, and replace the raw026 all-purpose bound
  # by 302 times the unit026 inventory plus 216 times G121.
  cz=-priced['Fabs'];cb=-priced['Babs'];p=priced['true/eq26']
  cg=4*cz-992*p;ce=priced['17known']+19*priced['17pairs']
  assert all(z>0 for z in (cz,cb,cg,ce))
  true=L[26]-4*ar['G121']
  assert R['17known']==17*D-a[10]; assert R['true/eq26']==302*L[26]-a[5]
  assert non+ee+cz*K['Fabs']+cb*K['Babs']-992*p*ar['G121']==target+cz*true+cb*ar['G337']+cg*ar['G121']-v*one
  assert v>[213,7][qq==24] and v<[214,8][qq==24]
  print('PASS',qq,nr,ne,len(target),'RHS',str(v),'coeff B,T,g,eta',*[str(y)for y in(cb,cz,cg,ce)])
