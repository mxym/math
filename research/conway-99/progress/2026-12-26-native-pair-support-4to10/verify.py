
from fractions import Fraction as F
from math import isqrt,comb
# Necessary conditions only. Subset size n, number of required -4 modes k.
def admissible(n,k):
 L=3+F(n,9);good=[]
 for e in range(n*L//2+1):
  d=F(2*e,n);b=d.numerator//d.denominator
  mlo=(2*b+1)*2*e-n*b*(b+1)
  mhi=2*(min((2*L-7)*2*e+n*L*(7-L),(L-4)*2*e+4*L*n)//2)
  for M in range(mlo,mhi+1,2):
   # Rational lower bound to sqrt(M/n); every operation checks an inequality outward.
   ell=max(d,F(isqrt(10**6*M//n),1000));s=6*e-6*n-70*k
   z=max(3*ell*ell-7*ell-6,F(s,n-k))if ell>=3 else F(s,n-k)
   rhs=4900*k+z*z+(s-z)**2/(n-k-1)
   if 27*M-10*e+36*n>=rhs:good.append((e,M,(27*M-10*e+36*n-rhs)//306))
 return good



from fractions import Fraction as F
from math import comb,isqrt
def cofn(S):
 a,b,c,d,e=S
 return [[c*e-d*d,c*d-b*e,b*d-c*c],[c*d-b*e,a*e-c*c,b*c-a*d],[b*d-c*c,b*c-a*d,a*c-b*b]]
def Hpoly(n,k,e,m,t,one=0):
 S=[n,0,2*e,6*t,3*m-4*e-6*t-2*one]
 S=[z-k*(-4)**j for j,z in enumerate(S)]
 ad=cofn(S);det=sum(j*x for j,x in zip(S[:3],ad[0]));poly=[det]+[0]*4
 for i in range(3):
  for j in range(3):poly[i+j]-=ad[i][j]
 return poly
def shifted(f,b):
 return [sum(f[k]*comb(k,j)*b**(k-j)for k in range(j,len(f)))for j in range(len(f))]


from functools import cache
@cache
def rc(n,e,M,S):
 o=99-n; eo=693-14*n+e; cross=14*n-2*e; mo=196*o-28*cross+12*n-2*e+2*n*n-M;v=o*mo-(2*eo)**2
 assert v>=0
 def lowroot(u):
  # t=(1+x+2eo/o)=(o(S+u)+2eo S)/(o S)
  h=S+u; tt=o*h+2*eo*S; uu=9*h+(27+o)*S
  # 2Rmin = (2o² S/tt) + 18 v o S³/(tt² uu); multiplied by S
  return 2*o*o*S*S*tt*uu+18*v*o*S**4,tt*tt*uu
 def highroot(u):
  h=S+u; tt=o*h+2*eo*S; uu=h-4*S
  assert uu>0
  return 2*o*o*S*S*tt*uu+2*v*o*S**4,tt*tt*uu
 F=[]
 for u in range(max(4*S,2*e*S//n,isqrt(M*S*S//n)),(27+n)*S//9+1):
  a,b=lowroot(u+1);c,d=highroot(u)
  if (14*S-u)*b>=a and (14*S-u-1)*d<=c:F.append(u)
 return F
from math import isqrt
def amin(l,h):return max(0,l,-h)
def allowed(n,k,j,e,t,M,Z,S):
 r=n-k-j-1;edge=2*e
 lowfrac=(2*e*S)//n;lowroot=isqrt(M*S*S//n)
 L=max(lowroot,lowfrac);H=(27+n)*S//9
 if M>n*(27+n)**2//81 or L>H:return False
 for u in rc(n,e,M,S):
  v=u+1
  l1=(4*k-3*j)*S-v;h1=l1+1
  l2=max(0,(2*e-16*k-9*j)*S**2-v**2);h2=(2*e-16*k-9*j)*S**2-u**2
  if l2>h2:continue
  l3=(6*t+64*k-27*j)*S**3-v**3;h3=(6*t+64*k-27*j)*S**3-u**3
  l4=max(0,(Z-256*k-81*j)*S**4-v**4);h4=(Z-256*k-81*j)*S**4-u**4
  if l4>h4:continue
  V=r*h2-amin(l1,h1)**2;D=r*h4-l2**2
  if V<0 or D<0:continue
  ps=(l1*l2,l1*h2,h1*l2,h1*h2);g=amin(r*l3-max(ps),r*h3-min(ps))
  if V*D<g*g:continue
  g0=12*S*S*r-S*l1-l2;g1=amin(12*S*S*l1-S*h2-h3,12*S*S*h1-S*l2-l3);g2=12*S*S*h2-S*l3-l4
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  g0=3*S*r-l1;g2=3*S*h2-l3;g1=amin(3*S*l1-h2,3*S*h1-l2)
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  g0=4*S*r+h1;g2=4*S*h2+h3;g1=amin(4*S*l1+l2,4*S*h1+h2)
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  return True
 return False
def both(n,k,t,S):
 b=99-n;ret=[]
 for e,M0 in goodrows[t]:
  j=2*e//n;ml=(2*j+1)*2*e-n*j*(j+1);L=14*n-2*e;h=L//b
  mh=min((2*(2*(27+n)-63)*9*e+n*(27+n)*(63-(27+n)))//81,(((27+n)-36)*2*e+4*(n+27)*n)//9,12*n-2*e+2*n*n-((2*h+1)*L-b*h*(h+1)))
  ss=2*e-2*high
  if ss<0:continue
  h1,h2=divmod(ss,n-2)
  ml=max(ml,2*high*high+(n-2)*h1*h1+h2*(2*h1+1))
  ml+=ml%2
  for M in ([M0] if ml<=M0<=mh else []):
   exM=12*n-2*e+2*n*n-M;ML=196*b-28*L+exM;eb=693-14*n+e;tb=231-7*n+e-t
   ds=2079-84*n+n*(n-1)//2+11*e-(M-2*e)//2+3*t
   top=(M-2*e-6*t)//8
   for c in range(top+1):
    if (M-2*e)//2-3*t-4*c<2*max(0,high*(high+1)//2-n+1-high//2):continue
    a=2*M-2*e+8*c;cb=c+ds;ab=2*ML-2*eb+8*cb
    if cb<0 or ab>3*ML-4*eb-6*tb:continue
    # share most λ intervals in coarse-to-fine passes
    if all(allowed(n,k,1,e,t,M,a,s) and allowed(b,max(0,45-n),max(0,54-n+k),eb,tb,ML,ab,s) for s in [1,8,64,S]):
     ret.append((e,M,c,(M-2*e)//2-4*c))
 return ret
def divc(x,y):return -((-x)//y)
def vecL3(n,e,M):
 s=e*2;v=n*M-s*s;a=2*n*s*M-s**3
 return divc(a-4*n*v,n*n), (a+3*n*v)//(n*n)
def comp4(n,k,j,e,t,m,c,w):
 s=2*e;r=n-k-j-1
 s1=-s+4*n*k-3*n*j
 s2=s*n*n-2*m*n+s*s-16*n*n*k-9*n*n*j
 s3=6*t*n**3-3*w*n*n+3*m*s*n-s**3+64*n**3*k-27*n**3*j
 U=(2*m-s+8*c)*n**4+4*s*w*n*n+2*m*m*n*n-4*s*s*m*n+s**4-256*n**4*k-81*n**4*j
 v=r*s2-s1*s1;g=12*n*n*r-n*s1-s2
 if v<=0 or g<=0:return None if v<0 or g<0 else (0,10**12) # safely relax equality
 if (3*n*r-s1)*(3*n*s2-s3)<(3*n*s1-s2)**2 or (4*n*r+s1)*(4*n*s2+s3)<(4*n*s1+s2)**2:return None
 min4=divc(s2*s2*v+(r*s3-s1*s2)**2,r*v)
 max4=12*n*n*s2-n*s3-divc((12*n*n*s1-n*s2-s3)**2,g)
 den=4*n**3;lo=divc(U-max4,den);hi=(U-min4)//den
 v=n*m-s*s;alpha=n*n*w-2*n*s*m+s**3
 if not -4*n*v<=alpha<=3*n*v:return None
 if v>0:
  ex=-2*n*s*w+s*s*m
  beta0=divc(v**3+alpha**2,n*v);beta1=(12*n*n*v-n*alpha+v*v)//n
  lo=max(lo,divc(beta0-ex,n*n));hi=min(hi,(beta1-ex)//(n*n))
 if hi<lo:return None
 return lo,hi
def walkcut(n,k,e,t,m,c):
 b=99-n;s=2*e;h=14*n-s;eb=693-14*n+e;sb=2*eb;tb=231-7*n+e-t;mb=196*b-28*h+12*n-s+2*n*n-m
 cb=c+2079-84*n+n*(n-1)//2+11*e-(m-s)//2+3*t
 x=2*n-14;y=2*b-14
 # w_out - w = y*s - x*sb + 13*(mb-m).
 dw=y*s-x*sb+13*(mb-m)
 l,r=vecL3(n,e,m);l1,r1=vecL3(b,eb,mb);l=max(l,l1-dw);r=min(r,r1-dw)
 for w in range(l+(l%2),r+1,2):
  wb=w+dw;L=comp4(n,k,1,e,t,m,c,w)
  if not L:continue
  R=comp4(b,max(0,45-n),max(0,54-n+k),eb,tb,mb,cb,wb)
  if not R:continue
  tsum=12*m-w+2*s*s-x*x*b-169*mb+26*wb+26*x*sb-2*x*mb
  lo=max(L[0],tsum-R[1]);hi=min(L[1],tsum-R[0])
  # L4=||B*deg||² = sum B*deg = M modulo two
  if lo+(lo-m)%2<=hi:return True
 return False

from collections import Counter,defaultdict
def whole(n,k):
 global high,goodrows
 ct=Counter()
 Q=admissible(n,k)
 for high in (12,13,14):
  # taking weakest legitimate bound for any adjacency at this ell
  ell=14-high;tmin=2*(7-ell)-(ell==0)
  goodrows=defaultdict(set)
  for e,m,tmax in Q:
   s=2*e-2*high;p=s//(n-2);lm=2*high**2+(2*p+1)*s-(n-2)*p*(p+1)
   if lm>m or tmin>tmax:continue
   x=max(F(2*e,n),F(isqrt(10**6*m//n),1000))
   for t in range(tmin,tmax+1):
    if not all(c<0 for c in shifted(Hpoly(n,k,e,m,t,2*max(0,high*(high+1)//2-n+1-high//2)),x)):goodrows[t].add((e,m))
  ct[high,'init']=sum(len(g)for g in goodrows.values())
  for t in list(goodrows):
   for e,m,c,r in both(n,k,t,128):
    ct[high,'joint']+=1
    if high==12:
     r0=n-26;live=[]
     for L in range(2*r0+1):
      f=4*r0-2*L;v=e-56-f
      if not 0<=v<=r0*(r0-1)//2:continue
      def F2(m,s):
       h,j=divmod(s,m);return m*h*(h-1)//2+j*h
      if F2(r0,2*v)+F2(24,f)>r0*(r0-1)-2*v+3*(t-10):continue
      live.append((L,v))
     if not live:continue
    ct[high,'vrest']+=1
    if walkcut(n,k,e,t,m,c):ct[high,'walk']+=1
 a=[sum(ct[h,z]for h in (12,13,14))for z in ('init','joint','vrest','walk')]
 assert [len(Q)]+a==EXPECTED[n,k],(n,k,len(Q),a)
 print('PASS',n,k,len(Q),a,flush=True)
EXPECTED={(31,4):[2873,3238,5082,33,0],(33,5):[2212,1217,1714,0,0],(35,6):[1728,456,388,0,0],(37,7):[1387,166,29,0,0],(39,8):[1182,100,8,0,0],(41,9):[1056,95,46,0,0],(43,10):[1008,99,174,71,0]}
for n,k in EXPECTED:whole(n,k)
