"""Verify the full vector identity at every station of every no-Fano M51/Y24 inventory.
Usage: python verify.py rank42-one-fano-rich.tar.gz
The pinned companion source is public at 2b6a274df0a988b4701d0367b72dd661968ee9f5,
research/conway-99/progress/2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz.
Requires Python and SymPy only. Auxiliary sources are read from the authenticated tar, not extracted.
The modular pre-elimination selects genuine integer identities; the final span test is exact over Q.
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
x,y=sm.symbols("x y");stock={}
for ln in """(0, 0) 1
(0, 22) 3*x/4 + 3*y/4 + 2
(0, 26) 3*x/2 - y/2 + 347
(0, 28) 12*x + 6*y + 124
(0, 30) 27*x/4 - 5*y/4 + 4782
(0, 32) 3*x - y + 15535
(0, 34) -9*x/2 + 15*y/2 + 50461
(0, 36) 156034 - 32*y
(0, 38) 15*x/2 - 5*y/2 + 466498
(0, 40) -12*x + 12*y + 1320304
(0, 42) -324*x - 268*y + 3654610
(1, 23) x
(1, 25) x/2 + y/2 + 1
(1, 29) -x - 6*y + 750
(1, 31) 13*x/2 + 9*y/2 + 2843
(1, 33) 10982 - 9*y
(1, 35) 12*x + 10*y + 37855
(1, 37) 18*x + 70*y + 125464
(1, 39) 29*x/2 + 23*y/2 + 388469
(1, 41) 19*x/2 - 53*y/2 + 1145297
(1, 43) 16*x + 148*y + 3175637
(2, 22) 51
(2, 30) 3*x/4 + 5*y/4 - 7
(2, 32) 4
(2, 34) 3*x/2 + 3*y/2 + 662
(2, 36) 14*x + 24*y + 1761
(2, 38) 31*x/4 + 41*y/4 + 18768
(2, 40) -6*x - 18*y + 70792
(2, 42) -49*x/2 - 89*y/2 + 241148
(2, 44) -5*x - 17*y + 752782
(2, 46) -21*x/2 - 51*y/2 + 2196407
(3, 33) 2 - y/2
(3, 35) 3
(3, 39) 3*x - 6*y + 534
(3, 41) 3*x/2 - y + 2299
(3, 43) -9*x + 3*y + 9822
(3, 45) -21*x + 4*y + 37922
(3, 47) 3*x/2 + 31*y/2 + 131059
(3, 49) -18*x + 6*y + 417486
(3, 51) 1246984 - 4*y
(3, 53) -42*x + 202*y + 3494483
(4, 44) y
(4, 46) 2*x + 6*y + 428
(4, 48) x + 5*y + 1569
(4, 50) -9*x - 7*y + 5628
(4, 52) -20*x - 21*y + 19426
(4, 54) -17*x/4 + 57*y/4 + 62728
(4, 56) -18*x - 4*y + 195314
(4, 58) -21*x/2 - 41*y/2 + 582463
(4, 60) -45*x - 116*y + 1644070
""".strip().splitlines():
 k,z=ln.split(') ',1);k=tuple(map(int,k[1:].split(',')));r=sm.sympify(z);stock[k]=(F(r.coeff(x)),F(r.coeff(y)),F(r.subs({x:0,y:0})))
def tr(z,i):
 a,t,k=z;aa=a+i;r=(aa+4)//9;return aa-9*r,t+23*i*i+2*i*(7*k+2*a)-22*aa*r+99*r*r,k+3*i+r
def valid(z):
 a,t,k=z
 if not S['basic'](a,t)or (9*k+a)**2>4*(9*t-11*a*a) or t-k*k<abs(-11*a-k):return False
 if a<0:a,k=-a,-k
 if (a,t)==(3,35)and abs(k)>1:return False
 if (a,t)==(2,32)and k not in(-2,-1,0,1):return False
 return True
def orbit(z):
 u=[tr(z,i)for i in range(-5,6)]
 if not all(valid(j)for j in u):return
 return min([*u,*[(-a,t,-k)for a,t,k in u]],key=lambda w:(9*w[1]-11*w[0]**2,w))
K={};by=defaultdict(dict)
for a,t in stock:
 for k in range(-8,9):
  o=orbit((a,t,k))
  if o is not None:by[a,t][k]=K.setdefault(o,len(K))
n=len(K);X=n;Y=n+1;ONE=n+2
eqs=[]
def eq(q):
 z=[q.get(i,0)for i in range(n+3)];de=lcm(*(F(v).denominator for v in z));z=[int(de*v)for v in z];g=gcd(*z)
 if g:eqs.append([v//g for v in z])
def term(q,j,c):
 q[j]+=c

for (a,t),(u,v,c)in stock.items():
 row=Counter()
 for k,j in by[a,t].items():row[j]+=1
 row[X]-=u;row[Y]-=v;row[ONE]-=c
 eq(row)
eq({by[1,23][3]:1,ONE:-1})
for de in range(0,18,2):
 for fr in fourier(42,de):
  z=Counter()
  for h,sec,m in [(h,'G',fr[h])for h in range(22)if fr[h]]+[(7*h,'C',fr[22+h])for h in range(4)if fr[22+h]]:
   for a,t in [(0,2*h),(3,2*h+11)]:
    if (a,t)not in by or sec=='C' and (9*t-11*a*a)%7:continue
    fac=8 if (9*t-11*a*a)%7 else 1
    for k,j in by[a,t].items():z[j]+=m*(1+int(a!=0))*fac*hp(de,9*k+a,72*h,44)
  eq(z)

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
 vec=Counter();v2=252*X**2+9*dot(h,times(GRAM,h));scale=3 if sh is None else 1
 for (a,t),wl in tab[sh,n0].items():
  bs=by.get((a,t))
  if not bs:continue
  wg=Counter(scale*dot(w,h)for w in wl)
  for k,j in bs.items():
   ip=(9*k+a)*X
   vec[j]+=(1+(a!=0))*sum(w*harmonic(de,ip+z,v2,2*n0)for z,w in wg.items())
 return vec
dirs=[(0,0,0,0),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2)]
for de in (2,4,6,8,10,14):
 for X in (1,2,3):
  for sh,h in product(sd,dirs):
   v,w,z=[hr(sh,n0,h,X,de) for n0 in (1,2,3)]
   if de==2:
    eq({i:48*v[i]+w[i] for i in range(n)})
    eq({i:195804*v[i]+z[i] for i in range(n)})
   else:
    A,B={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de]
    eq({i:z[i]-A*v[i]-B*w[i] for i in range(n)})
print('aux complete',len(eqs),flush=True)
bs={};pr=1000003;ee=[]
for row in eqs:
 v=[int(c)%pr for c in row]
 for i in sorted(bs):
  if v[i]:
   a=v[i];v=[(x-a*y)%pr for x,y in zip(v,bs[i])]
 if not any(v):continue
 j=next(i for i,x in enumerate(v)if x);a=pow(v[j],-1,pr);bs[j]=[x*a%pr for x in v];ee.append(row)
eqs=ee


# First moment: nine-shell pointed covariance cross term.
chart=[(0,22,4,0),(0,28,1,0),(1,23,2,1),(1,25,8,1),(2,30,4,2),(2,32,2,2),(3,33,12,0),(3,35,6,0),(4,44,12,1)]
v=[0]*(n+3)
for a,t,wt,r in chart:
 m=wt*r-(18 if (a,t)==(1,23)else 0)
 u,vv,c=stock[a,t];v[X]+=m*F(a,9)*u;v[Y]+=m*F(a,9)*vv;v[ONE]+=m*F(a,9)*c
 for kk,jj in by[a,t].items():v[jj]+=m*kk
R,piv=sm.Matrix(eqs).to_DM().rref();R=R.to_Matrix()
v=sm.Matrix([v]);assert v-v[:,list(piv)]*R[:len(piv),:]==sm.zeros(1,n+3)
print("F1 PASS",n,len(piv))
# Homogeneous traceless physical quadratic tensor.
from math import comb
ats=list(stock);row=[];N=len(ats)
for fr in fourier(42,2):
 q=Counter()
 for h,sec,m in [(h,'G',fr[h])for h in range(22)if fr[h]]+[(7*h,'C',fr[22+h])for h in range(4)if fr[22+h]]:
  for at in [(0,2*h),(3,2*h+11)]:
   if at not in stock or sec=='C' and (9*at[1]-11*at[0]**2)%7:continue
   fac=8 if (9*at[1]-11*at[0]**2)%7 else 1
   q[at]+=(1+int(at[0]!=0))*fac*m
 row.append([q[k] for k in ats])
dirs=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,1,1,1),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2),(1,2,-3,2),(2,-3,2,1)]
for de in (2,4,6,8,10,14):
 for sh,H in product(sd,dirs):
  def Q(h):
   rr=Counter();v2=9*dot(H,times(GRAM,H));sc0=3 if sh is None else 1
   for at,vv in tab[sh,h].items():
    if at not in stock:continue
    ww=Counter(sc0*dot(w,H) for w in vv)
    for u,m in ww.items():
     co=sum(comb(de-2*j,2)*c*u**(de-2*j-2)*(v2*2*h)**j for j,c in enumerate(harmonic_formula(de))if de-2*j>=2)
     rr[at]+=m*co*(1+int(at[0]!=0))
   return [rr[k]for k in ats]
  i,j,k=[Q(h)for h in (1,2,3)]
  if de==2:row+= [[c+48*d for c,d in zip(j,i)],[c+195804*d for c,d in zip(k,i)]]
  else:
   x,y={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de];row.append([v-x*u-y*w for u,w,v in zip(i,j,k)])

SHELL=[(a,t) for a,t,w,r in chart]; v=sm.Matrix([[next((wt for a,t,wt,r in chart if at==(a,t)),0) for at in ats]])
row.append([int(at==(0,0))for at in ats])
R,piv=sm.Matrix(row).to_DM().rref();R=R.to_Matrix()
assert v-v[:,list(piv)]*R[:len(piv),:]==sm.zeros(1,len(ats))
print("F2 PASS",len(ats),len(piv))
u,y=sm.symbols('W t')
alp=0;bet=0
for a,k,wt,r in chart:
 x,z,c=stock[a,k];m=x*u+z*y+c
 alp+=wt*r*r*(m-99*int((a,k)==(1,23)))
 bet+=wt*((F(k)-F(11*a*a,9))*m/44-49*int((a,k)==(1,23)))
assert sm.expand(alp)==18*u+36*y-270 and sm.expand(bet)==14*u+14*y
print("trace and offset PASS",sm.expand(alp),sm.expand(bet))
for t in range(5):
 pairs=[]
 for W in range(t%2,[618,617,616,615,612][t]+1,2):
  for E in range(0,min(W-99,2*(W-360-3*t))+1,2):
   if (16*W+3114+54*t+9*E)**2<=2*(E+3*t+10)*(W+t)*(W+2*t-15):pairs.append((W,E))
 print("t,Wmin,Wmax,Emin,Emax",t,min(w for w,e in pairs),max(w for w,e in pairs),min(e for w,e in pairs),max(e for w,e in pairs))
 assert min(w for w,e in pairs)==[556,557,558,559,558][t]
