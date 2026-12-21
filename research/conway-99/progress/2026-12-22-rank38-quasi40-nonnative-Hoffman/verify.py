#!/usr/bin/env python3
"""Verify two physical bounds. Usage: python3 verify.py high-atlas/rank40.json.gz dual.json.gz."""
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
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4'
chart=json.loads(gzip.decompress(raw));V={k:Vec(map(F,v))for k,v in chart['native'].items()};P=50
first=list(V)[:281];assert set(first)<=set(dict(chart['ie']))
S={'i':first};assert len(V['_o'])==139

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
   out+=50*V['nonneg'+str(('W',z))]
   if (9*t-11*a*a)%7==0:out-=49*V['nonneg'+str(('C',z))]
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
for k in ('U018','U024','U026','U121','U228','U230'):
 rr=row();xs(rr,V[k]);E(rr)
rr=row();xs(rr,V['_o']);E(rr,1)
for k,lo,hi in [('C222',1,None),('G014',0,4),('G123',0,805)]:
 if lo:rr=row();xs(rr,V[k],-1);U(rr,-lo)
 if hi:rr=row();xs(rr,V[k]);U(rr,hi)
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
 for a,t,ls in [(1,23,[(-1,22),(0,77)]),(3,39,[(-1,154),(0,77)])]:
  for s,nn in ls:
   rr=row();Cnt(rr,1,a,t,s,-1);U(rr,-nn)
 for s in range(-5,6):
  if s not in (-1,0,1,2):
   rr=row();Cnt(rr,1,2,22,s);E(rr)
 rr=row();Cnt(rr,1,2,22,2);E(rr,1)
 rr=row();Cnt(rr,1,2,22,1);xs(rr,V['G014'],-1);U(rr)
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
       Cnt(r,0,a,t,s,z);Cnt(r,1,a,t,s,49*z)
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
   r=row();fac=(-1)**((22+a0-r0)//2)*F(7)**(-9+2*(i-a0)-dd//2)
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
for j in range(139):atom(('x',j))
N=len(cols)
def uarray(r,b):return [F(r.get(i,0)) for i in range(N)]+[-F(b)]
@cache
def flq(x):return x

def nvec(v):return [F(v[cols[i][1]])if cols[i][0]=='x' else F(0) for i in range(N)]+[F(0)]
def toba(o):
 if isinstance(o,str):return nvec(V[o])
 c,a,t,s=o;key=('cnt',c,*corbit(a,t,s));li=[F(0)]*(N+1);li[idx[key]]=1;return li

Rubs=[uarray(r,h)for r,h in ub];ee=[uarray(r,h)for r,h in eq]
for i,c in enumerate(cols):
 if c[0]!='x':
  l=[F(0)]*(N+1);l[i]=-1;Rubs.append(l)
data=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))
assert N==296 and len(Rubs)==602
for z in data:
 v=toba(z['obj']);assert z['sign']==1
 for i,w in z['u']:
  w=F(w);assert w>0
  v=[x+w*y for x,y in zip(v,Rubs[i])]
 for i,w in z['e']:v=[x-F(w)*y for x,y in zip(v,ee[i])]
 lb=F(z['lb']);assert v==[F(0)]*N+[lb]
 print(z['obj'],lb,-(-lb.numerator//lb.denominator))
