"""Exact certificate: no affine 5-cycle of eligible 22-hosts at two Fanos on the
rank-42 support contained in {026,228,230}. Python 3.10+, standard library only.
The scalar shell means are the independently published 51-row affine atlas.
All orbit populations, Fourier rows, mixed moments and the final sign are regenerated.
"""
from math import lcm,gcd,isqrt
from itertools import product,combinations_with_replacement
from collections import Counter,defaultdict
from functools import cache
from fractions import Fraction as F
import base64,zlib,json
STK={tuple(k):tuple(F(c,2)for c in v)for k,v in [[[1,23],[0,2,14,0,0,198]],[[4,44],[0,0,0,0,2,0]],[[3,35],[0,0,0,2,0,0]],[[2,22],[2,0,0,0,0,0]],[[0,14],[0,0,2,0,0,0]],[[0,0],[0,0,0,0,0,2]],[[0,22],[1,1,6,-1,1,54]],[[0,26],[10,10,74,6,6,1170]],[[0,28],[56,68,372,40,56,4092]],[[0,30],[85,37,328,3,21,8930]],[[0,32],[116,-28,80,-12,-36,22350]],[[0,34],[230,-70,246,-14,-46,82182]],[[0,36],[688,28,1636,12,-36,279772]],[[0,38],[1214,-46,2986,-30,-66,866496]],[[0,40],[2000,-196,5028,-176,-148,2519388]],[[0,42],[2540,-1840,2168,-1344,-1728,6999168]],[[1,29],[10,8,74,10,-2,1772]],[[1,31],[6,0,78,-8,-4,5378]],[[1,33],[30,12,306,2,-6,21640]],[[1,35],[40,10,646,-16,6,74680]],[[1,37],[56,-104,688,-112,0,237832]],[[1,39],[170,14,3092,-40,8,769744]],[[1,41],[416,84,6780,52,12,2277668]],[[1,43],[320,-174,10278,-240,90,6318036]],[[2,28],[0,2,14,2,2,196]],[[2,30],[-3,3,24,2,4,433]],[[2,32],[-12,6,54,4,6,1214]],[[2,34],[-40,-10,-16,-14,-10,2390]],[[2,36],[-200,-52,-196,-80,-32,8654]],[[2,38],[-225,-21,288,-26,-16,46937]],[[2,40],[-448,28,1204,32,4,167188]],[[2,42],[-860,-66,1812,-30,-106,519678]],[[2,44],[-1572,-84,4176,-76,-108,1577500]],[[2,46],[-2480,-186,8052,-100,-216,4500850]],[[3,33],[2,2,12,1,1,101]],[[3,39],[32,26,166,8,8,2026]],[[3,41],[-10,14,164,-7,9,6537]],[[3,43],[-108,-36,24,0,-12,21552]],[[3,45],[-270,-120,-94,-34,-70,77680]],[[3,47],[-334,-4,1454,-12,24,278778]],[[3,49],[-702,-72,2802,-72,-24,863790]],[[3,51],[-1040,58,6990,14,50,2552824]],[[3,53],[-2630,-440,10144,-224,48,7079496]],[[4,46],[0,8,74,0,16,1656]],[[4,48],[20,-4,8,0,4,1710]],[[4,50],[60,-12,24,0,-8,7020]],[[4,52],[160,8,344,40,6,31460]],[[4,54],[275,-61,362,-50,-24,105437]],[[4,56],[600,-48,1416,-10,-20,355282]],[[4,58],[1090,-38,3586,-10,-58,1105570]],[[4,60],[1912,-434,4138,-160,-576,3147454]]]}
GRAM=((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4))
DUAL7=((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2))
SHIFTS=((-2,0,0,0),(-2,1,0,0),(-1,1,-1,1))
sds=[None,*SHIFTS]
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def times(m,x):return tuple(dot(row,x)for row in m)
def possible(a,t):return t>=11*a and(t-11*a)%2==0 and not(a==0 and 0<t<14)and not(a==1 and t<=19)and(a,t)!=(2,24)
absent={(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,26),(3,37)}
def basic(a,t):return possible(abs(a),t)and(abs(a),t)not in absent
def projections(shift,shell):
 scale=1 if shift is None else 3
 bounds=[isqrt(scale**2*2*shell*GRAM[i][i])for i in range(4)]
 offsets=[((0,)*4,1)]if shift is None else[(tuple(j*x for x in times(GRAM,shift)),3)for j in (-1,0,1)]
 table=defaultdict(list)
 for offset,step in offsets:
  entries=[range(-b+(b+r)%step,b+1,step)for b,r in zip(bounds,offset)]
  for w in product(*entries):
   h=dot(w,times(DUAL7,w))
   if h>14*shell*scale**2:continue
   charges=(0,3)if shift is None else((-dot(shift,w)+4)%9-4,)
   for a in charges:
    t,rem=divmod(126*shell-(9//scale**2)*h+11*a*a,9)
    if a>=0 and rem==0 and possible(a,t):table[a,t].append(w)
 return table
TP={(s,h):projections(s,h)for s in sds for h in (1,2,3)}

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

 mat=[bs[i][:22]+[v*7**(RR//2-11+d//2)for v in ws[i][:4]]for i in sorted(bs)]
 mat=[list(map(F,r))for r in mat];piv=[];i=0
 for j in range(26):
  k=next((k for k in range(i,len(mat))if mat[k][j]),None)
  if k is None:continue
  mat[i],mat[k]=mat[k],mat[i];r=mat[i];f=r[j];r=[v/f for v in r];mat[i]=r
  for k,w in enumerate(mat):
   if k!=i and w[j]:mat[k]=[u-w[j]*v for u,v in zip(w,r)]
  piv.append(j);i+=1
 out=[]
 for j in range(26):
  if j in piv:continue
  v=[F(0)]*26;v[j]=1
  for i,k in enumerate(piv):v[k]=-mat[i][j]
  out.append(simp(v))
 return out

A5=[[15,-10,0,0,0,0,0,0,0],[-10,15,0,0,0,0,0,0,0],[0,0,15,-10,0,0,0,0,0],[0,0,-10,15,0,0,0,0,0]]+[[0,0,0,0]+[11 if i==j else -4 if (i-j)%5 in (1,4) else 1 for j in range(5)]for i in range(5)]
hpoly9=hp;DT=5;QINT=25
def cyc(q):
 q=tuple(q);return min((u+u)[i:i+5]for u in (q,q[::-1])for i in range(5))
@cache
def masscy(q):return len({(t+t)[i:i+5]for t in (q,q[::-1])for i in range(5)})
def sortp(q):return tuple(x for u in sorted((sorted(q[:2]),sorted(q[2:4])))for x in u)
def orbp(q):
 a,b,c,d=q
 return {(a,b,c,d),(a,b,d,c),(b,a,c,d),(b,a,d,c),(c,d,a,b),(c,d,b,a),(d,c,a,b),(d,c,b,a)}
def kern(y,a): # y=25 K^{-1}q; class numerator 100(J-K)^-1 q = -4*y+10*a.
 t=tuple((-4*z+10*a)%100 for z in y);return keyred(t)
@cache
def keyred(t):
 return min((*sortp(z),*cyc(z[4:]))for v in (-1,1)for s in (0,50)for z in [tuple((v*x+s)%100 for x in t)])
# mean coset has 25 times its exact physical residual square. Inequalities approximating the integral contacts are constant per coset.
rawq=defaultdict(list);keyinf={};cat={};tops=Counter();tab=defaultdict(Counter);certbad=set()
# short target hull, including t of forbidden raw fields with same translated projections.
nmax=56
nmm=sorted(set(STK));print('nmax actual',max(t for a,t in STK),flush=True);nmax=max(nmax,max(t for a,t in STK))
T=[[0]*9 for _ in range(9)];T[0][1]=T[1][0]=T[2][3]=T[3][2]=2
for i in range(5):T[4+i][4+(i+1)%5]=T[4+(i+1)%5][4+i]=1
sizes=[(i,j,1+7*T[i][j])for i in range(9)for j in range(i+1,9)]
hs=[tuple(1-3*(i==j)-T[i][j]for i in range(9))for j in range(9)];hpr={(*sortp(h),*cyc(h[4:]))for h in hs}
fs={(*sortp(tuple(int(i==j)-int(i==(j^1))for i in range(4))),0,0,0,0,0)for j in range(4)}
@cache
def allow(a,t,dd):
 if not basic(a,t):return False
 if not basic(-a,t):return False
 if a==0 and t==14:return dd in fs
 if (a,t)==(2,22):return dd in hpr or dd==(1,1,1,1,0,0,0,0,0)
 if (a,t)==(3,33):return len(set(dd)-{0,1})==0 and dd[0]==dd[1] and dd[2]==dd[3]
 # The following site-independent bound includes every translate by a single chosen actual host.
 for q in set(dd):
  d=4*a-7*q
  for m in (-2,-1,1,2):
   u=a+2*m;L=(u+4)//9;nn=t+22*m*m+2*m*d-22*u*L+99*L*L
   if not basic(u-9*L,nn):return False
 return True
for a in range(5):
 vs=sorted((4*a-d)//7 for d in range(-isqrt(22*nmax),isqrt(22*nmax)+1)if(d-4*a)%7==0)
 pc=list(combinations_with_replacement(vs,2));qp=list(combinations_with_replacement(pc,2));cc=defaultdict(list);S2=Counter();
 for e in product(vs,repeat=5):
  if e[0]==min(e)and cyc(e)==e:
   p1=tuple(dot(row[4:],e)for row in A5[4:]);cc[sum(e)].append((dot(e,p1),e,p1,masscy(e)))
 for v in cc.values():v.sort()
 nseen=0
 for (x1,x2),(x3,x4)in qp:
  q0=(x1,x2,x3,x4);ys=(15*x1-10*x2,15*x2-10*x1,15*x3-10*x4,15*x4-10*x3)
  bd=7*sum(x*y for x,y in zip(q0,ys))+15*a*a
  ds=orbp(q0)
  for qs,e,ee,wt in cc[2*a-sum(q0)]:
   hp=bd+7*qs
   if hp>25*nmax:break
   q=(*q0,*e);y=(*ys,*ee);key=kern(y,a);nseen+=1
   if key not in keyinf:
    el=sum(n*min(z,25-z)**2 for i,j,n in sizes for z in [(y[i]+y[j]-5*a)%25])
    keyinf[key]=(el,q,a);cat[key]=len(cat)
   ci=cat[key];el=keyinf[key][0];lo=(hp+24)//25;lo+=((lo-a)%2)
   for t in range(lo,nmax+1,2):
    r=25*t-hp;kk=(ci,r)
    if r*25<el or not allow(a,t,q):
     certbad.add(kk);continue
    if (a,t)not in STK:continue
    rawq[a,t].append((q,kk));
    for u in ds:tab[a,t,tuple(4*a-7*v for v in u)][kk]+=wt
    tops[a,t]+=len(ds)*wt
 print('QENUM',a,nseen,len(cat),len(certbad),sum(len(c)for c in tab.values()),flush=True)
print('modes',[(at,tops[at])for at in [(0,14),(2,22),(3,33),(2,28)]],flush=True)
# Physical 9-host footprint at every canonical 123 and its actual Fano translations.
def orbKey(a,t,q):
 y=times(A5,q);hp=7*sum(x*r for x,r in zip(q,y))+15*a*a;return cat[kern(y,a)],25*t-hp
# All four old true hosts, and the five new ones, are under symmetry; actual counts in every integral q cell (not just indices).
known123=Counter()
for i,j,sg in sizes:
 q=tuple(int(k in (i,j))for k in range(9));known123[q]+=sg
 for k in (0,2):
  if q[k]!=q[k+1]:
   q1=list(q);q1[k],q1[k+1]=q1[k+1],q1[k];known123[tuple(q1)]+=sg
mark=Counter()
for q,v in known123.items():j=orbKey(1,23,q);mark[j]=max(v,mark[j])
for h in hs:
 j=orbKey(2,22,h);assert j not in certbad
for j in mark:assert j not in certbad
ix={k:i for i,k in enumerate(sorted({k for vv in tab.values()for k in vv}-certbad))}
print('SURV',len(ix),'holes',len(certbad),flush=True)
for at in [(0,14),(2,22),(3,33),(0,26),(2,28),(2,30)]:
 print('SHELL',at,len({j for (a,t,d),vv in tab.items()if(a,t)==at for j in vv if j in ix}),sum(m for(a,t,d),vv in tab.items()if(a,t)==at for j,m in vv.items()if j in ix),flush=True)

# Small exact model using only ordinary totals, the nine actual host indicators and canonical point fields.
N=len(ix);pars=5;ONE=N+pars
def stock(at):return Counter({N+i:v for i,v in enumerate(STK[at])})
def cnt(at):
 r=Counter()
 for (a,t,d),vv in tab.items():
  if (a,t)==at:r.update({ix[j]:m for j,m in vv.items() if j in ix})
 return r
eqs=[];ineq=[]
def mk(ro,t=None):
 allr=[F(ro.get(i,0))for i in range(ONE+1)];d=lcm(*(v.denominator for v in allr));g=gcd(*(int(v*d)for v in allr));return [int(v*d)//(g or 1)for v in allr]
for at in STK:
 rr=cnt(at);rr.subtract(stock(at));eqs.append(mk(rr))
eqs.append(mk({N+2:1,ONE:-4}))
for su in hs:
 j=orbKey(2,22,su);eqs.append(mk({ix[j]:1,ONE:-1}))
for su in [tuple(int(i==j)-int(i==(j^1))for i in range(9))for j in range(4)]:
 j=orbKey(0,14,su);eqs.append(mk({ix[j]:1,ONE:-1}))
for j,m in mark.items():ineq.append(mk({ix[j]:1,ONE:-m}))
ineq+=[mk({N:1,ONE:-9}),mk({N:-1,ONE:19})]
print('SIMPLE',N,len(eqs),len(ineq),flush=True)

# Ledger directions involving real new label axes.
def c5(e):return {(s+s)[i:i+5]for s in (e,e[::-1])for i in range(5)}
@cache
def ax4(q,x):return Counter(sum(z*v for z,v in zip(u,x))for u in orbp(q))
@cache
def ax5(q,x):return Counter(sum(z*v for z,v in zip(u,x))for u in c5(q))
@cache
def atab(at,x):
 a,t=at;H=defaultdict(Counter)
 for q,kk in rawq[at]:
  if kk not in ix:continue
  j=ix[kk];i4=ax4(q[:4],x[:4]);i5=ax5(q[4:],x[4:])
  for p,m in i4.items():
   for s,n in i5.items():H[14*a*sum(x)-63*(p+s)][j]+=m*n
 return H
dd=[[63*(3*(i==j)+T[i][j])-35 for j in range(9)]for i in range(9)]
def normx(x):return sum(dd[i][j]*x[i]*x[j]for i in range(9)for j in range(9))
hh0=((0,0,0,0),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2))
@cache
def aux(sh,h,x,de,H):
 ro=Counter();v2=63*normx(x)+9*dot(H,times(GRAM,H));sc=3 if sh is None else 1
 for w,wl in TP[sh,h].items():
  if w not in rawq:continue
  wg=Counter(sc*dot(s,H)for s in wl)
  for ip,mult in atab(w,x).items():
   v=(1+(w[0]!=0))*sum(nn*hpoly9(de,ip+s,v2*2*h,48)for s,nn in wg.items())
   if v:ro.update({j:v*mm for j,mm in mult.items()})
 return ro
def nextaxis(x):
 out=[]
 for de in range(0,18,2):
  for fr in fourier(42,de):
   ro=Counter()
   for h,sec,m in [(h,'G',fr[h])for h in range(22)if fr[h]]+[(7*h,'C',fr[22+h])for h in range(4)if fr[22+h]]:
    for a,t in [(0,2*h),(3,2*h+11)]:
     if (a,t)not in rawq or sec=='C'and(9*t-11*a*a)%7:continue
     fac=m*(1+(a!=0))*(1 if sec=='C'or(9*t-11*a*a)%7==0 else 8)
     for ip,ww in atab((a,t),x).items():
      val=fac*hpoly9(de,ip,18*normx(x)*h,44)
      if val:ro.update({j:val*m for j,m in ww.items()})
   if ro:out.append(mk(ro))
 for de in (2,4,6,8,10,14):
  for sh,H in product(sds,hh0):
   r=[aux(sh,h,x,de,H)for h in (1,2,3)]
   for mul in ([(48,1,0),(195804,0,1)]if de==2 else [dict([(4,(-151740,-192,1)),(6,(99180,552,1)),(8,(-50220,-432,1)),(10,(22140,312,1)),(14,(2700,72,1))])[de]]):
    ro=Counter()
    for c,v in zip(mul,r):
     if c:ro.update({i:c*h for i,h in v.items()})
    if ro:out.append(mk(ro))
 aux.cache_clear();return out
xxs=[(4,),(4,5),(4,6),(0,4),(0,1,4),(0,2,4),(4,5,6),(4,5,7),(0,4,5),(0,4,6)]
dirs=[]
for ps in xxs:
 x=[0]*9
 for j in ps:x[j]=1
 dirs.append(tuple(x))
for ps,sg in [((4,5),(1,-1)),((4,6),(1,-1)),((0,4),(1,-1)),((0,4,5),(1,1,-1)),((0,2,4,6),(2,-1,1,-1)),((0,1,2,4,5),(2,1,-1,2,-1)),((4,5,6,7),(1,1,2,-1)),((0,1,2,4,5,6),(2,-1,1,1,2,-1))]:
 x=[0]*9
 for j,a in zip(ps,sg):x[j]=a
 dirs.append(tuple(x))


# Only identifiers and positive integer weights are stored. Reconstruct the small rational
# nullspace chart, then verify every column on the original integer rows. Modular arithmetic
# proposes rational coefficients and proves independence; it is not a feasibility test.
cert=json.loads(zlib.decompress(base64.b64decode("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")))
ids=list(map(tuple,cert['ids']));wanted=set(ids);allrows={}
for j,r in enumerate(eqs):
 if ('basic',j)in wanted:allrows['basic',j]=r
for i,x in enumerate(dirs[:6]):
 for j,r in enumerate(nextaxis(x)):
  if ('axis',i,j)in wanted:allrows['axis',i,j]=r
 print("Rebuilt direction",i+1,flush=True)
assert len(wanted)==len(ids)==len(allrows)==352
rows=[allrows[k]for k in ids];P=cert['p'];Q=cert['q']+[ONE];assert sorted(P+Q)==list(range(ONE+1))
n=len(P);f=len(Q);M=[[r[j]for j in P+Q]for r in rows]
def solve_mod(prime):
 # The selected square pivot minor must be invertible at every indicated prime.
 A=[[int(z%prime)for z in r]for r in M]
 for k in range(n):
  j=next(i for i in range(k,n)if A[i][k]);A[k],A[j]=A[j],A[k];a=A[k];iv=pow(a[k],-1,prime);piv=[z*iv%prime for z in a[k+1:]];a[k]=1;a[k+1:]=piv
  for i in range(k+1,n):
   c=A[i][k]
   if c:A[i][k]=0;A[i][k+1:]=[(z-c*v)%prime for z,v in zip(A[i][k+1:],piv)]
 for k in range(n-1,-1,-1):
  piv=A[k][n:]
  for i in range(k):
   c=A[i][k]
   if c:A[i][n:]=[(z-c*v)%prime for z,v in zip(A[i][n:],piv)]
 return [a[n:]for a in A]
ALL=[];md=1
for prime in (1000003,1000033,1000037,1000039,1000081,1000099):
 z=solve_mod(prime)
 if not ALL:ALL=z;md=prime;continue
 inv=pow(md,-1,prime)
 for i,row in enumerate(z):
  ALL[i]=[u+md*(((v-u)*inv)%prime)for u,v in zip(ALL[i],row)]
 md*=prime
 print("Reconstructed modulo",prime,flush=True)
@cache
def recon(v):
 if not v:return F(0)
 lim=isqrt(md//2);r,b,p,q=md,v,0,1
 while b>lim:
  k=r//b;r,b,p,q=b,r-k*b,q,p-k*q
 assert q and abs(q)<=lim and gcd(q,b)==1
 return F(b,q)
term=cert['terms'];gap=cert['gap'];g=[0]*(ONE+1)
for i,w in term:
 assert w>0
 if i<ONE:g[i]+=w
 else:
  for j,v in enumerate(ineq[i-ONE]):g[j]+=w*v
assert len(term)==62 and gap==503631646788
# The homogeneous constant coordinate is one in any inventory, so adding the gap
# gives a row which must vanish identically on the solution space.
g[-1]+=gap
for j,jj in enumerate(Q):
 v=[recon(r[j])for r in ALL];den=lcm(*(h.denominator for h in v));vi=[int(h*den)for h in v]
 for row in M:assert sum(a*b for a,b in zip(row,vi)if a and b)==den*row[n+j]
 assert sum(g[i]*vi[k]for k,i in enumerate(P))==den*g[jj]
print("PASS: 409 residue/energy types; 352 independent exact equations; 62 actual nonnegative quantities would have weighted sum",-gap)

