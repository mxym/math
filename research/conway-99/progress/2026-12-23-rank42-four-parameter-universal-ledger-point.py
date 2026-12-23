"""Verify the full vector identity at every station of every terminal no-Fano M,Y inventory.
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
(0, 22) M/2 + 3*W/4 - Y/4 + 3*t/4 - 91/4
(0, 26) 5*M + 3*W/2 - Y/2 - t/2 + 187/2
(0, 28) 28*M + 12*W - 2*Y + 6*t - 1298
(0, 30) 85*M/2 + 27*W/4 - 41*Y/4 - 5*t/4 + 10581/4
(0, 32) 58*M + 3*W + 11*Y - t + 12544
(0, 34) 115*M - 9*W/2 + 47*Y/2 + 15*t/2 + 89051/2
(0, 36) 344*M - 8*Y - 32*t + 138514
(0, 38) 607*M + 15*W/2 + 31*Y/2 - 5*t/2 + 870989/2
(0, 40) 1000*M - 12*W - 2*Y + 12*t + 1269310
(0, 42) 1270*M - 324*W - 76*Y - 268*t + 3590068
(1, 23) W
(1, 25) W/2 + Y/2 + t/2 - 1/2
(1, 29) 5*M - W - 6*t + 495
(1, 31) 3*M + 13*W/2 + 5*Y/2 + 9*t/2 + 5365/2
(1, 33) 15*M - 5*Y - 9*t + 10232
(1, 35) 20*M + 12*W - Y + 10*t + 36838
(1, 37) 28*M + 18*W + 14*Y + 70*t + 123994
(1, 39) 85*M + 29*W/2 - 25*Y/2 + 23*t/2 + 768343/2
(1, 41) 208*M + 19*W/2 - 13*Y/2 - 53*t/2 + 2269417/2
(1, 43) 160*M + 16*W - 17*Y + 148*t + 3167528
(2, 22) M
(2, 30) -3*M/2 + 3*W/4 + Y/4 + 5*t/4 + 275/4
(2, 32) -6*M - Y + 313
(2, 34) -20*M + 3*W/2 - Y/2 + 3*t/2 + 3367/2
(2, 36) -100*M + 14*W + 24*t + 6861
(2, 38) -225*M/2 + 31*W/4 + 21*Y/4 + 41*t/4 + 97959/4
(2, 40) -224*M - 6*W - 4*Y - 18*t + 82228
(2, 42) -430*M - 49*W/2 - 13*Y/2 - 89*t/2 + 526195/2
(2, 44) -786*M - 5*W - Y - 17*t + 792871
(2, 46) -1240*M - 21*W/2 + 65*Y/2 - 51*t/2 + 4519099/2
(3, 33) M - Y/2 - t/2 - 95/2
(3, 35) Y
(3, 39) 16*M + 3*W - 6*Y - 6*t - 264
(3, 41) -5*M + 3*W/2 - 9*Y - t + 2581
(3, 43) -54*M - 9*W + 9*Y + 3*t + 12549
(3, 45) -135*M - 21*W + 22*Y + 4*t + 44741
(3, 47) -167*M + 3*W/2 - 5*Y/2 + 31*t/2 + 279167/2
(3, 49) -351*M - 18*W - 18*Y + 6*t + 435441
(3, 51) -520*M - 22*Y - 4*t + 1273570
(3, 53) -1315*M - 42*W + 66*Y + 202*t + 3561350
(4, 44) t
(4, 46) 2*W - 2*Y + 6*t + 434
(4, 48) 10*M + W + 3*Y + 5*t + 1050
(4, 50) 30*M - 9*W - 3*Y - 7*t + 4107
(4, 52) 80*M - 20*W - 4*Y - 21*t + 15358
(4, 54) 275*M/2 - 17*W/4 + 5*Y/4 + 57*t/4 + 222847/4
(4, 56) 300*M - 18*W + Y - 4*t + 180011
(4, 58) 545*M - 21*W/2 + 7*Y/2 - 41*t/2 + 1109315/2
(4, 60) 956*M - 45*W + 92*Y - 116*t + 1595038""".splitlines():
 kk,expr=ln.split(') ',1);k=tuple(map(int,kk[1:].split(',')));Wv,Tv,Vv,Mv=sm.symbols("W t Y M");r=sm.sympify(expr);stock[k]=tuple(F(r.coeff(s))for s in (Wv,Tv,Vv,Mv))+(F(r.subs({Wv:0,Tv:0,Vv:0,Mv:0})),)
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
n=len(K);X=n;Y=n+1;V=n+2;MM=n+3;ONE=n+4
eqs=[]
def eq(q):
 z=[q.get(i,0)for i in range(n+5)];de=lcm(*(F(v).denominator for v in z));z=[int(de*v)for v in z];g=gcd(*z)
 if g:eqs.append([v//g for v in z])
def term(q,j,c):
 q[j]+=c

for (a,t),(u,v,w,m,c)in stock.items():
 row=Counter()
 for k,j in by[a,t].items():row[j]+=1
 row[X]-=u;row[Y]-=v;row[V]-=w;row[MM]-=m;row[ONE]-=c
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



mods=[n+4,n,n+1,59,5,29,62,37,97,1,3,6,8,9,11,17,20,n+2,n+3]
ids=[i for i in range(n+5)if i not in mods]+mods
A=sm.Matrix(eqs)[:,ids];B,piv=A.to_DM().rref();B=B.to_Matrix()
print('universal RREF',len(eqs),len(piv),'free', [ids[i]for i in range(n+5)if i not in piv],flush=True)
# The remaining station chart is explicitly allowed to use the displayed non-independent coordinates.
keep=[];from collections import defaultdict
for j in range(n):
 if j in mods:vec=[int(i==j)for i in mods]
 else:
  jj=ids.index(j)
  assert jj in piv and all(B[piv.index(jj),i]==0 for i in range(len(ids)-len(mods))if i!=jj)
  vec=[-B[piv.index(jj),ids.index(i)]for i in mods]
 keep.append(list(map(str,vec)))
import json
if '--data' in sys.argv:print('GENERAL DATA',json.dumps(keep,separators=(',',':')))

frozen=[[F(v)for v in row]for row in keep]
def rawp(a,t):
 return [sum((k+F(a,9))*frozen[j][i]for k,j in by[a,t].items())for i in range(19)]
def checkrow(p,coef):
 assert not any(sum(c*rawp(*k)[i]for c,k in zip(coef,p))for i in range(19))
ss=[(1,23),(1,25),(2,30),(2,32),(3,33),(3,35),(4,44)]
for co in [[-1,5,-1,1,-3,3,0],[-4,2,2,1,0,0,3]]:checkrow(ss,co)
checkrow([(1,23),(2,22),(4,44),(3,35),(3,33),(2,32),(4,50)],[18,-84,17,6,-42,-3,-4])
M0,W0,t0,Y0=sm.symbols("M W t Y")
def stock0(at):
 a,b,c,e,g=stock[at];return a*W0+b*t0+c*Y0+e*M0+g
ch=[(0,22,4),(0,28,1),(1,23,2),(1,25,8),(2,30,4),(2,32,2),(3,33,12),(3,35,6),(4,44,12)]
assert not sm.expand(sum(w*((k-F(11*a*a,9))*stock0((a,k))/44-49*int((a,k)==(1,23)))for a,k,w in ch)-14*(W0+t0+M0-51))
print('VERIFIED all M,Y, seven-centroid relations, actual-host price and nine-shell energy')
