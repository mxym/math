
"""Exact certificate; pass the published rank38-five-support-54/station-atlas.tar.gz."""
import os,sys,hashlib,json,tarfile,io,gzip
from pathlib import Path
from fractions import Fraction as F
class Vec(tuple):
 def __add__(self,o):return Vec(x+y for x,y in zip(self,o))
 def __sub__(self,o):return Vec(x-y for x,y in zip(self,o))
 def __mul__(self,c):return Vec(c*x for x in self)
 __rmul__=__mul__
 def __neg__(self):return -1*self
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb
def conv(p,q,N):
 return [sum(p[j]*q[i-j]for j in range(i+1)if i-j<len(q)and j<len(p)) for i in range(N+1)]
@lru_cache(None)
def invrows(w):
 a,r=divmod(w,3);N=2*a;B=[]
 theta=[sum(1 for i in range(-10,11)for j in range(-10,11)if i*i+i*j+2*j*j==n)for n in range(N+1)]
 for k in range(N+1):
  j=a-k;p=[1]
  for _ in range(r):p=conv(p,theta,N)
  for i in range(1,N+1):
   e=3*a+4*j+(3*a-4*j if i%7==0 else 0)
   # generalized (1-q^i)^e
   x=[0]*(N+1);v=1
   for t in range(N//i+1):x[t*i]=v;v=v*(t-e)//(t+1)
   p=conv(p,x,N)
  B.append([0]*k+p[:N-k+1])
 rr=[]
 for i in range(N+1):
  vv=[0]*(N+1);vv[i]=1
  for j in range(i):
   for k in range(j+1):vv[k]-=B[j][i]*rr[j][k]
  rr.append(vv)
 return rr

import math, ast, json, tarfile, io, base64
from math import isqrt
from functools import cache

from fractions import Fraction as F
ATLAS=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(ATLAS).hexdigest()=='106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5'
T=tarfile.open(fileobj=io.BytesIO(ATLAS));S=json.load(T.extractfile('stable38.json'));V={k:Vec(map(F,v))for k,v in S['v'].items()};P=344
def possible(a,t):
    return (t >= 11*abs(a) and (t-a)%2 == 0 and not (a==0 and 0<t<14)
            and not (abs(a)==1 and t<=19) and not (abs(a)==2 and t==24))


def switch(z,n):
    a,t,k=z
    A,T,i=a+n, t+23*n*n+2*n*(7*k+2*a), k+3*n
    j=(A+4)//9
    return A-9*j, T-22*A*j+99*j*j, i+j


@cache
def orbit(z):
    seq=[switch(z,n) for n in range(-12,13)]
    seq += [(-a,t,-i) for a,t,i in seq]
    return min(seq,key=lambda z:(9*z[1]-11*z[0]**2,z))


@cache
def values(a,t):
    return tuple(k for k in range(-isqrt(t),isqrt(t)+1)
                 if 84*k*k+6*(4*k+2*a)**2+(3*k-9*a)**2<=84*t
                 and all(possible(*switch((a,t,k),n)[:2]) for n in range(-4,5)))


def admissible(z):
    for n in range(-5,6):
        a,t,k=switch(z,n)
        if not possible(a,t) or (t<100 and k not in values(a,t)):
            return False
    return True



def get(c,a,t):
 out=0*V['_o'];key=('C' if c else 'G')+'%d%02d'%(a,t)
 for i in values(a,t):
  z=orbit((a,t,i))
  if not admissible(z):continue
  if c:out+=V['nonneg'+str(('C',z))]
  else:
   out+=344*V['nonneg'+str(('W',z))]
   if (9*t-11*a*a)%7==0:out-=343*V['nonneg'+str(('C',z))]
 if key in V:assert out==V[key],key
 return out
from itertools import product
from functools import lru_cache
from collections import defaultdict


import time,os,sys
now=time.monotonic()

sigpop={0:77,1:22}
MISS={(0,18),(0,24),(0,26),(1,21)}
Q={(0,k)for k in (0,*range(14,43,2))}|{(1,k)for k in range(21,44,2)}|{(2,k)for k in (22,*range(26,47,2))}|{(3,k)for k in range(33,54,2)}|{(4,k)for k in range(44,61,2)}

def newpossible(a,t,s):
 if not possible(a,t)or(abs(a),t)in MISS:return False
 return 49*(9*s+2*a)**2<=154*(9*t-11*a*a)
cols=[];idx={}
def atom(k):
 if k not in idx:idx[k]=len(cols);cols.append(k)
 return idx[k]
def row():return defaultdict(F)
def ae(r,k,c=1):
 if c:r[atom(k)]+=c
def xs(r,v,s=1):
 for j,w in enumerate(v):
  if w:ae(r,('x',j),s*w)
def addto(r,z,s=1):
 for k,v in z.items():r[k]+=s*v
eq=[];ub=[]
def E(r,b=0):eq.append(({i:v for i,v in r.items()if v},F(b)))
def U(r,b=0):ub.append(({i:v for i,v in r.items()if v},F(b)))
for k in S['i']:
 r=row();xs(r,V[k],-1);U(r)
for k in ('U018','U024','U026','U121','U228','U230','C014'):r=row();xs(r,V[k]);E(r)
r=row();xs(r,V['_o']);E(r,1)
for k,lo,hi in [('G014',0,4),('G016',0,2310),('G020',11930,None),('G337',97150,None),('G123',0,805),('G335',0,1948),('G226',4755,None)]:
 if lo:r=row();xs(r,V[k],-1);U(r,-lo)
 if hi:r=row();xs(r,V[k]);U(r,hi)

raw={}
@cache
def corbit(a,t,s):
 out=[]
 for m in range(-7,8):
  A=a+2*m;T=t+22*m*m+2*m*(7*s+4*a);ss=s+2*m;J=(A+4)//9
  T-=22*A*J-99*J*J;A-=9*J;ss+=2*J
  if not newpossible(A,T,ss):return None
  if abs(A)==3 and T==37 and (ss if A>0 else -ss) not in (-2,-1,0):return None
  out.append((9*T-11*A*A,min((A,T,ss),(-A,T,-ss))))
 return min(out)[1]
def Cnt(r,c,a,t,s,factor=1):
 if (a,t)not in Q or not newpossible(a,t,s)or(c and(9*t-11*a*a)%7):return
 z=corbit(a,t,s)
 if z is not None:ae(r,('cnt',c,*z),factor)
def glob():
 for c in (0,1):
  for a,t in sorted(Q):
   if c and (9*t-11*a*a)%7:continue
   rr=row();xs(rr,get(c,a,t),-1)
   for s in range(-6,7):Cnt(rr,c,a,t,s)
   E(rr)
   if c:
    for s in range(-6,7):
     rr=row();Cnt(rr,c,a,t,s);Cnt(rr,0,a,t,s,-1);U(rr)
 H=V['C222'];dt=('delta',)
 rr=row();xs(rr,H,-1);U(rr,-1)
 rr=row();ae(rr,dt);xs(rr,H,-1);U(rr,-1)
 rr=row();xs(rr,V['C339']-22*H,-1);U(rr,-231)
 rr=row();xs(rr,get(1,1,23)-V['C339']+22*H);U(rr,-132)
 for a,t,tabH in [(2,22,{2:(1,0,0),0:(-1,1,-1),-1:(0,0,1)}),(3,39,{1:(22,0,0),0:(63,14,-14),-1:(146,8,13),-2:(0,0,1)}),(1,23,{0:(77,0,0),-1:(22,0,0)})]:
  for s in range(-5,6):
   k,h,d=tabH.get(s,(0,0,0))
   rr=row();Cnt(rr,1,a,t,s);xs(rr,H,-h);ae(rr,dt,-d)
   if a==2:E(rr,k)
   else:U({j:-v for j,v in rr.items()},-k)
from itertools import product,combinations_with_replacement
from math import isqrt
GRAM = ((2, 1, 0, 0), (1, 4, 0, 0), (0, 0, 2, 1), (0, 0, 1, 4))
DUAL7 = ((4, -1, 0, 0), (-1, 2, 0, 0), (0, 0, 4, -1), (0, 0, -1, 2))
SHIFTS = ((-2, 0, 0, 0), (-2, 1, 0, 0), (-1, 1, -1, 1))
PAIRS = list(combinations_with_replacement(range(4), 2))
FAMILIES = (
    ((0, 24), (1, 25), (2, 28)),
    ((0, 20), (1, 21), (1, 27), (2, 30)),
    ((0, 16), (0, 18), (0, 26), (3, 37)),
)
# Coefficients of a zero linear combination of the folded shell populations.
TOTAL_ROW = {
    (0, 0): -131246, (0, 14): -2873, (0, 16): -1284, (0, 18): 2056,
    (0, 20): 2056, (0, 24): 1250, (0, 26): 584, (1, 21): 2056,
    (1, 23): -2366, (1, 25): 2056, (1, 27): 532, (2, 26): -1064,
    (2, 28): -22, (2, 30): 976, (3, 33): -1456, (3, 35): -1978,
    (3, 37): 144, (4, 44): -1874, (4, 46): -135,
}


def dot(x, y):
    return sum(i*j for i, j in zip(x, y))


def times(matrix, x):
    return tuple(dot(row, x) for row in matrix)


def projections(shift,shell):
    """Return all integral projection numerators at fixed squared norm 2*shell."""
    scale = 1 if shift is None else 3
    bounds = [isqrt(scale**2 * 2 * shell * GRAM[i][i]) for i in range(4)]
    offsets = [((0,)*4, 1)] if shift is None else [
        (tuple(j*x for x in times(GRAM, shift)), 3) for j in (-1, 0, 1)]
    table = defaultdict(list)
    for offset, step in offsets:
        entries = [range(-b + (b+r) % step, b+1, step) for b, r in zip(bounds, offset)]
        for w in product(*entries):
            h = dot(w, times(DUAL7, w))
            if h > 14*shell*scale**2:
                continue
            charges = (0, 3) if shift is None else ((-dot(shift,w)+4) % 9 - 4,)
            for a in charges:
                scaled_norm = (9 // scale**2) * h
                t, rem = divmod(126*shell - scaled_norm + 11*a*a, 9)
                if a >= 0 and rem == 0 and (a,t) in Q:
                    table[a,t].append(w)
    return table


@cache
def hpp(N,dd):
 p=[F(1)]
 for k in range(dd//2):p.append(-p[-1]*F((dd-2*k)*(dd-2*k-1),2*(k+1)*(N+2*dd-2*k-4)))
 return p
@cache
def hh(N,dd,t,v2):
 return sum(p*t**(dd-2*k)*v2**k for k,p in enumerate(hpp(N,dd)))
def put48():
 from collections import Counter
 print('48 start',flush=True)
 for si,sh in enumerate([None,*SHIFTS]):
  tab={n:projections(sh,n)for n in (1,2,3)};sc=1 if sh is None else 3
  for dd in (2,4,6,8,10):
   for par in ((0,0,0,0),(1,2,3,1),(1,-1,1,-2)):
    norm=F(22,9)+dot(par,times(GRAM,par))
    R={}
    for n in (1,2,3):
     r=row()
     for (a,t),ls in tab[n].items():
      hist=Counter(F(dot(u,par),sc) for u in ls)
      for s in range(-6,7):
       if not newpossible(a,t,s):continue
       z=(1+(a!=0))*sum(num*hh(48,dd,s+F(2*a,9)+v,2*n*norm)for v,num in hist.items())
       Cnt(r,0,a,t,s,z);Cnt(r,1,a,t,s,343*z)
     R[n]=r
    for co in ([(48,1,0),(195804,0,1)] if dd==2 else [{4:(-151740,-192,1),6:(99180,552,1),8:(-50220,-432,1),10:(22140,312,1)}[dd]]):
     r=row()
     for j,b in enumerate(co,1):addto(r,R[j],b)
     E(r)
 print('48 done',round(time.monotonic()-now,1),flush=True)
def put44(maxn=21,mxd=16):
 for dd in range(0,mxd+1,2):
  w=22+dd;a0,r0=divmod(w,3);R=invrows(w)
  for j in range(4):
   i=2*a0-j
   if i<0 or i>maxn:continue
   r=row();fac=(-1)**((22+a0-r0)//2)*F(7)**(-8+2*(i-a0)-dd//2)
   for cc,h,sc,lmult in [(0,i,1,1),(1,j,7,-fac)]:
    for n,cm in enumerate(R[h]):
     if not cm:continue
     m=2*n*sc
     for aa,t in [(0,m),(3,m+11)]:
      if (aa,t) not in Q:continue
      for s in range(-6,7):
       if newpossible(aa,t,s):Cnt(r,cc,aa,t,s,(1+(aa!=0))*cm*lmult*hh(44,dd,s+F(2*aa,9),F(22*m,63)))
   E(r)
 print('44 done',time.monotonic()-now,flush=True)


glob();put44();put48()
assert (len(cols),len(eq),len(ub))==(179,192,476)

import itertools
from collections import Counter
gate=0;extra0=1;ll=0;k=2
def build_k(k):
 g12=6-9*k; GG=22*36-g12*g12
 def dualok(a,t,s,r):
  if not newpossible(a,t,s):return False
  A=9*s+2*a;B=9*r+3*a
  if 7*(36*A*A-2*g12*A*B+22*B*B)>(9*t-11*a*a)*GG:return False
  if abs(a)==3 and t==37:
   ss=s if a>0 else -s;rr=r if a>0 else -r
   if ss not in (-2,-1,0) or rr not in ((-2,-1,0) if gate else (-3,-2,-1,0)):return False
  if a==0 and t in (14,16,20,22) and abs(r)>1:return False
  if abs(a)==2 and t==22 and r not in ((-1,0) if a>0 else (0,1)):return False
  return True
 @cache
 def orbit2(a,t,s,r):
  rs=[]
  for m in range(-4,5):
   for n in range(-3,4):
    A=a+2*m+3*n
    T=t+22*m*m+39*n*n+2*m*n*(12-7*k)+2*m*(7*s+4*a)+2*n*(7*r+6*a)
    S1=s+2*m-k*n;R1=r-k*m+3*n
    j=(A+4)//9;T-=22*A*j-99*j*j;A-=9*j;S1+=2*j;R1+=3*j
    if not dualok(A,T,S1,R1):return None
    rs.append((9*T-11*A*A,min((A,T,S1,R1),(-A,T,-S1,-R1))))
  return min(rs)[1]
 @cache
 def vals2(a,t,s):
  if not newpossible(a,t,s) or corbit(a,t,s) is None:return ()
  return tuple((r,z) for r in range(-14,15) if dualok(a,t,s,r) and (z:=orbit2(a,t,s,r)) is not None)
 def C2(rr,c,a,t,s,r,w=1):
  if not w or (a,t) not in Q or c and (9*t-11*a*a)%7:return
  if not dualok(a,t,s,r):return
  z=orbit2(a,t,s,r)
  if z is not None:ae(rr,('cnt2',k,c,*z),w)
 assert orbit2(2,22,2,-k) is not None
 assert orbit2(3,39,-k,3) is not None
 for a,t in sorted(Q):
  for s in range(-6,7):
   for ch in (0,1):
    if ch and (9*t-11*a*a)%7:continue
    rr=row();Cnt(rr,ch,a,t,s,-1)
    for r,z in vals2(a,t,s):ae(rr,('cnt2',k,ch,*z))
    if rr:E(rr)
   if not (9*t-11*a*a)%7:
    for r,z in vals2(a,t,s):
     rr=row();ae(rr,('cnt2',k,1,*z));ae(rr,('cnt2',k,0,*z),-1);U(rr)
 # Fixed two actual normals: translated exact local controls and literal triangle stations.
 rr=row();C2(rr,1,3,39,-k,3);E(rr,1)
 assert rr
 for s in range(-6,7):
  rr=row();C2(rr,1,3,39,s,2)
  if rr:E(rr)
  if s!=-k:
   rr=row();C2(rr,1,3,39,s,3)
   if rr:E(rr)
 for r,l in [(1,k),(-1,12-6*k),(0,10+5*k)]:
  if not l:continue
  rr=row();C2(rr,1,1,23,-1,r,-1);U(rr,-l)
 for r,S1 in [(1,3-k),(-1,24+6*k),(0,50-5*k)]:
  rr=row();C2(rr,1,1,23,0,r,-1);U(rr,-S1)
 if extra0 and k==0:
  rr=row();C2(rr,1,3,39,0,-3)
  if rr:E(rr)
 # Coefficient facts for all actual literal D_U with the fixed T.
 # p_T unknown number of T-prisms, never identified with a mean.
 Tpr=('private-triangle-prisms',k)
 rr=row();ae(rr,Tpr);U(rr,12)
 for s,n in [(-1,12),(0,6)]:
  rr=row();C2(rr,1,3,39,s,-1,-1);U(rr,-n)
 for r,m,b in [(3,0,1),(-1,3,162),(-2,-3,36),(-3,1,0),(0,-1,32)]:
  rr=row()
  for s in range(-6,7):C2(rr,1,3,39,s,r,-1)
  ae(rr,Tpr,m);U(rr,-b)
 # L=0 conditional rows for 123 and all native339 template marginals.
 if extra0:
  rr=row();xs(rr,V['C339']-22*V['C222']);E(rr,231)
  rr=row();xs(rr,V['C123']);E(rr,99)
  for r,n in [(-2,6*k),(-1,12+3*k),(0,10-9*k)]:
   rr=row();C2(rr,1,3,39,1,r)
   if rr:E(rr,n)
   else:assert n==0
  rr=row();xs(rr,V['C222'],-1);U(rr,-4)
  rr=row();xs(rr,V['C222']);U(rr,6)
  for s in range(-6,7):
   rr=row();C2(rr,1,3,39,s,1)
   if rr:E(rr)
 phys_dirs={dd:[(1,0),(0,1)]+[(1,b)for b in range(-dd//2,dd//2+1)if b] for dd in range(2,13,2)}
 phys_dirs[0]=[(1,0)]
 if ll<1:
  phys_dirs={dd:[(1,0),(0,1),(1,1),(1,-1)] if dd else [(1,0)] for dd in phys_dirs}
 def dg(i,j):
  return F(22*i*i+2*g12*i*j+36*j*j,9)
 def dp(i,j,a,s,r):
  return i*(s+F(2*a,9))+j*(r+F(a,3))
 print('joint columns',len(cols), 'rows',len(eq),len(ub),flush=True)
 def put44ct(maxn=21,mxd=16):
  for dd in range(0,mxd+1,2):
   w=22+dd;a0,r0=divmod(w,3);R=invrows(w)
   for i,jj in phys_dirs[dd]:
    qn=dg(i,jj)
    for j in range(4):
     inf=2*a0-j
     if inf<0 or inf>maxn:continue
     rr=row();fac=(-1)**((22+a0-r0)//2)*F(7)**(-8+2*(inf-a0)-dd//2)
     for cc,h,sc,lmult in [(0,inf,1,1),(1,j,7,-fac)]:
      for n,cm in enumerate(R[h]):
       if not cm:continue
       m=2*n*sc
       for a,t in [(0,m),(3,m+11)]:
        if (a,t) not in Q:continue
        for s in range(-6,7):
         for r,z in vals2(a,t,s):
          if cc and (9*t-11*a*a)%7:continue
          ae(rr,('cnt2',k,cc,*z),(1+(a!=0))*cm*lmult*hh(44,dd,dp(i,jj,a,s,r),qn*F(m,7)))
     if rr:E(rr)
  print('joint 44',len(eq),time.monotonic()-now,flush=True)
 def put48ct():
  for sh in [None,*SHIFTS]:
   tab={n:projections(sh,n)for n in (1,2,3)};sc=1 if sh is None else 3
   for dd in (2,4,6):
    for par in ((0,0,0,0),(1,2,3,1),(1,-1,1,-2)) if ll else ((0,0,0,0),(1,2,3,1)):
     projected={n:{(a,t):Counter(F(dot(u,par),sc) for u in ls) for (a,t),ls in tab[n].items()}for n in (1,2,3)}
     for i,jj in phys_dirs[dd]:
      R={};norm=dg(i,jj)+dot(par,times(GRAM,par))
      for n in (1,2,3):
       rr=row()
       for (a,t),hist in projected[n].items():
        for s in range(-6,7):
         for r,z in vals2(a,t,s):
          v=dp(i,jj,a,s,r)
          val=(1+(a!=0))*sum(num*hh(48,dd,v+u,2*n*norm)for u,num in hist.items())
          ae(rr,('cnt2',k,0,*z),val)
          if (9*t-11*a*a)%7==0:ae(rr,('cnt2',k,1,*z),343*val)
       R[n]=rr
      for co in ([(48,1,0),(195804,0,1)] if dd==2 else [{4:(-151740,-192,1),6:(99180,552,1),8:(-50220,-432,1),10:(22140,312,1)}[dd]]):
       rr=row()
       for j,b in enumerate(co,1):addto(rr,R[j],b)
       if rr:E(rr)
  print('joint 48',len(eq),time.monotonic()-now,flush=True)
 put44ct(mxd=8);put48ct()
 return C2,vals2
 
bs=[build_k(kk)for kk in (0,1)]
for a,t in sorted(Q):
 for s in range(-6,7):
  for ch in (0,1):
   if ch and(9*t-11*a*a)%7:continue
   for kk,(C2,V2) in enumerate(bs):
    rr=row()
    for r,z in V2(a,t,s):C2(rr,ch,a,t,s,r,r*(77 if kk==0 else 154))
    fac=(-21*a+21*s)if kk==0 else (-56*a-21*s)
    Cnt(rr,ch,a,t,s,-fac)
    if rr:E(rr)
for s in (-2,-1,0):
 a,t=3,37
 for r,b,m in [(-3,0,1),(-2,39,-3),(-1,153,3),(0,39,-1)]:
  rr=row()
  for kk,(C2,_) in enumerate(bs):
   C2(rr,0,a,t,s,r,77 if kk==0 else 154)
  Cnt(rr,0,a,t,s,-b)
  if not gate:ae(rr,('337-theta-per-C-angle',s),-m)
  if rr:E(rr)
for s,cut in [(0,24),(-1,4)]:
 rr=row();bs[1][0](rr,0,3,37,s,-2,-154);Cnt(rr,0,3,37,s,cut)
 if not gate:ae(rr,('337-theta-per-C-angle',s),-2)
 U(rr)
if extra0:
 for s in (0,-1):
  rr=row();bs[0][0](rr,1,3,39,-1,-3,77);bs[1][0](rr,1,3,39,s,-3,-154);E(rr)
print('coupled',len(cols),len(eq),len(ub),flush=True)

import sys,time,collections,math

from flint import fmpq as FQ
nn=len(cols)
def cv(x):return FQ(x.numerator,x.denominator)
qeq=[{**{i:cv(v)for i,v in rr.items()},**({nn:-cv(b)}if b else{})} for rr,b in eq]
freq=collections.Counter(i for rr in qeq for i in rr if i<nn)
order=sorted(range(nn),key=lambda i:(2 if cols[i][0]=='x' else 0,freq[i],i))+[nn]
loc={i:j for j,i in enumerate(order)}
def axpy(y,x,c):
 for i,a in x.items():
  q=y.get(i,0)+c*a
  if q:y[i]=q
  else:y.pop(i,None)
mp={}
for rr in sorted(qeq,key=len):
 d={loc[i]:v for i,v in rr.items()}
 while d:
  j=min(d);p=d[j]
  if j==nn:raise ValueError('exact equation contradiction')
  if j not in mp:
   del d[j];mp[j]={i:-v/p for i,v in d.items()};break
  del d[j];axpy(d,mp[j],p)
for j in sorted(mp,reverse=True):
 rr=mp[j]
 for i,v in list(rr.items()):
  if i in mp:del rr[i];axpy(rr,mp[i],v)
free=[i for i in range(nn)if i not in mp]
ff={i:j for j,i in enumerate(free)}
def red(rr,b):
 d={loc[i]:cv(v)for i,v in rr.items()if v}
 if b:d[nn]=-cv(b)
 for j,q in list(d.items()):
  if j in mp:del d[j];axpy(d,mp[j],q)
 rhs=-d.pop(nn,FQ(0))
 return d,rhs
fps=[]
for rr,b in ub:
 d,r=red(rr,b)
 if not d and r<0:raise ValueError('exact constant inequality contradiction')
 if d:fps.append((d,r))
for i,t in enumerate(cols):
 if t[0]!='x':
  d,r=red({i:F(-1)},F(0))
  if not d and r<0:raise ValueError('exact nonnegative constant contradiction')
  if d:fps.append((d,r))
obj,colb=red({idx['cnt',0,*corbit(3,37,0)]:F(1)},F(0))
print('exact free',len(free),len(fps),flush=True)
weights=[[32,"-24080/691"],[95,"-3981972/7601"],[99,"-338238/691"],[243,"-302991/30404"],[247,"-4737/1382"],[251,"-121073/30404"],[258,"-291349/30404"],[267,"-7793/691"],[303,"-1566040/7601"],[304,"-1170953/15202"],[376,"-5489/24876"],[377,"-5489/49752"],[565,"-1062320/7601"],[635,"-1390543/186570"],[636,"-1390543/373140"],[819,"-425124/21421"],[905,"-69807/15202"],[906,"-13128/7601"],[907,"-19521/30404"],[928,"-32649/30404"],[963,"-100695/15202"],[965,"-2112637/1382"],[979,"-484576589/10945440"],[1039,"-165069/46988"],[1040,"-55023/23494"],[1041,"-55023/46988"],[1079,"-6181/691"],[1141,"-8228607/7601"],[1142,"-8228607/15202"],[1196,"-6181/691"],[1229,"-70015133/1970732"],[1313,"-5489/5528"],[1314,"-5489/8292"],[1315,"-5489/16584"],[1316,"-556207407/3941464"],[1317,"-156555635/1478049"],[1318,"-836267939/11824392"],[1588,"-13356/13129"],[1589,"-8904/13129"],[1590,"-4452/13129"],[1636,"-6963/40078"],[1672,"-40116857/3607020"],[1716,"-8752/4837"],[1747,"-12362/691"],[1783,"-1390543/165840"],[1788,"-318843/21421"],[1792,"-106281/85684"],[1874,"-318843/85684"],[1875,"-106281/42842"],[1880,"-106281/21421"],[1881,"-212562/21421"],[1938,"-17504/14511"],[1939,"-8752/14511"],[1998,"-2321/40078"],[1999,"-2321/20039"],[2000,"-1390543/248760"],[2001,"-1390543/497520"]]
assert (len(cols),len(eq),len(ub),len(free),len(fps))==(1281,1711,1016,381,2062)
assert len(weights)==57 and len({i for i,_ in weights})==57
check={}; constant=-colb
for i,v in weights:
 w=FQ(v);assert w<0
 rr,bb=fps[i];axpy(check,rr,w);constant+=w*bb
assert check==obj and constant==FQ(270780175,21421)
print('EXACT',constant,'therefore M_C >= 12641, no negative triangle assumption')
