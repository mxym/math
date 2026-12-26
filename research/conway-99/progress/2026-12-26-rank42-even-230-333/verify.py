"""Exact site-difference tests for nontrivial even Fourier characters. Arguments: archive, 2 or 4."""
import io,tarfile,types,sys,hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import sympy as sm
from functools import cache
from itertools import product
from math import gcd,lcm
b=Path(sys.argv[1]).read_bytes()
mode=int(sys.argv[2]);assert mode in (2,4)
assert hashlib.sha256(b).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b'
T=tarfile.open(fileobj=io.BytesIO(b));src=lambda f:T.extractfile(next(n for n in T.getnames()if n.endswith('/'+f))).read().decode()
fl=types.ModuleType('flint');sys.modules['flint']=fl;fl.fmpq_mat=None
for f in ('short_shell_moments','higher_moments'):
 mod=types.ModuleType(f);sys.modules[f]=mod;mod.__file__='/tmp/'+f+'.py';exec(src(f+'.py').split('if __name__')[0],mod.__dict__)
from higher_moments import rows, projections, SHIFTS,GRAM,dot,times

from collections import Counter,defaultdict
from math import isqrt


Z={};exec(src('hoff-source.py').split('def main():')[0],Z)
Z['illegal']={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,26),(3,35),(3,37),(4,44)}
basic=Z['basic'];harmonic=Z['harmonic'];raw=rows()
for r in raw:
 for a,b,v in [((1,25),(0,16),8),((1,27),(0,18),9),((1,27),(2,26),2),((0,26),(1,21),8)]:r[b]=r.get(b,0)-v*r.get(a,0)
sd=[None,*SHIFTS];tab={(sh,n):projections(sh,n)for sh in sd for n in(1,2,3)}
keys=sorted(set().union(*raw,*tab.values()))
def den(a,t):return 1 if (9*t-11*a*a)%7==0 else 8
def m2(s,n):
 k,r=divmod(s,n);return (n-r)*k*k+r*(k+1)**2
def valid2(a,t,j):
 if not basic(a,t):return False
 if (9*j+a)**2>4*(9*t-11*a*a):return False
 if t<j*j+m2(-11*a-j,98):return False
 if a<0:a,j=-a,-j
 
 if (a,t)==(2,22) and j not in (-1,0):return False
 if (a,t)==(3,33) and j not in (-1,0):return False
 return True
def trans(z,l):
 a,t,j=z;s=a+l;c=(s+4)//9
 return (s-9*c,t+23*l*l+2*l*(7*j+2*a)-22*s*c+99*c*c,j+3*l+c)

import json,random
D=Path(__file__).resolve().parent
G=[((i,j),((-t*j)%7,(t*i)%7))for i,j in product(range(7),repeat=2)if (i*i+j*j)%7==1 for t in(1,-1)]
def neg(x):return tuple(-i%7 for i in x)
def canon(z):
 a,t,j,x=z
 zs=[(*trans((a,t,j),l),x)for l in range(-5,6)]
 for a,t,j,x in zs:
  if not valid2(a,t,j)or(abs(a),t)==(2,22):return
  if (abs(a),t)in((0,22),(0,26),(2,28),(2,30))and abs(j)>1:return
 return min([*zs,*[(-a,t,-j,neg(x))for a,t,j,x in zs]],key=lambda z:(9*z[1]-11*z[0]*z[0],z))

def rot(c):return ((2*c[0]-2*c[1])%7,(2*c[0]+2*c[1])%7)
K={};by=defaultdict(dict)
for a,t in keys:
 for c in product(range(7),repeat=2):
  if c==(0,0) or (9*t-11*a*a-6*dot(c,c))%7:continue
  for j in range(-5,6):
   W=[];cc=c
   for i in range(8):
    w=canon((a,t,j,cc));W.append(w);cc=rot(cc)
   if W[0] is None:continue
   V=min(W);ii=[i for i,k in enumerate(W)if k==V]
   if len({i%mode for i in ii})>1:continue
   if mode==2:k=K.setdefault(V,len(K));sg=(-1)**ii[0]
   else:k=K.setdefault((V,ii[0]%2),len(K));sg=(-1)**(ii[0]//2)
   by[a,t][c,j]=(k,sg)
N=len(K);P=1000003;bs={};eqs=[]
def eq(vec,b=0):
 x=[F(v)for v in [*vec,b]];d=lcm(*(v.denominator for v in x));z=[int(d*v)for v in x];g=gcd(*z)
 if not g:return
 z=[v//g for v in z];v=np.asarray([j%P for j in z],np.int64)
 for i in sorted(bs):
  if v[i]:v=(v-v[i]*bs[i])%P
 if np.any(v):
  j=int(np.flatnonzero(v)[0]);bs[j]=v*pow(int(v[j]),-1,P)%P;eqs.append(z)

def put(d):
 v=[0]*N
 for (i,sg),w in d:
  v[i]+=sg*w
 eq(v)
for at,bins in by.items():
 for c in {cc for cc,j in bins}:put((key,1)for (cc,j),key in bins.items()if cc==c)
@cache
def am(sh,n,h,g):
 z={};sc=1 if sh is None else 3
 for (a,t),ww in tab[sh,n].items():
  for w in ww:
   c=tuple((w[i]+5*w[i+1])*pow(sc,-1,7)%7 for i in(0,2));c=tuple(p%7 for p in times(g,c))
   z.setdefault((a,t,c),Counter())[3//sc*dot(w,h)]+=1
 out=[]
 for at,ml in by.items():
  for (c,k),(i,sg) in ml.items():
   wg=z.get((*at,c))
   if wg:out.append((i,sg*(1+int(at[0]!=0)),9*k+at[0],wg))
 return out
def hr(sh,n,h,g,Y,de):
 v=[0]*N;v2=252*Y*Y+9*dot(h,times(GRAM,h));hc={}
 for i,sg,k,wg in am(sh,n,h,g):
  x=k*Y
  for zz in wg:
   w=x+zz
   if w not in hc:hc[w]=harmonic(de,w,v2,2*n)
  v[i]+=sg*sum(vv*hc[x+z]for z,vv in wg.items())
 return v
print('N',N,'rank phase totals',len(bs),flush=True)
H=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2),(1,1,-1,-1)]
for de in(2,4,6,8,10,14):
 para=list(product(sd,H,G,(1,2,3,4)));random.Random(de).shuffle(para);no=0;last=len(bs)
 for ii,(sh,h,g,Y)in enumerate(para):
  r,s,t=[hr(sh,n,h,g,Y,de)for n in(1,2,3)]
  if de==2:eq([v+48*u for u,v in zip(r,s)]);eq([v+195804*u for u,v in zip(r,t)])
  else:
   x,y={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de];eq([v-x*i-y*j for i,j,v in zip(r,s,t)])
  if len(bs)==last:no+=1
  else:no=0;last=len(bs)
  if no>70:break
 print('degree',de,'rank',len(bs),'N',N,'step',ii+1,flush=True)



# Modular pivot rank proves a rational lower bound on row rank. All kernel
# and character tests below are integer exact, and dimensions meet.
B=np.asarray(json.loads((D/('kernel%d.json'%mode)).read_text()),dtype=object)
d={2:6,4:10}[mode];assert N=={2:108,4:216}[mode] and len(bs)==len(eqs)==N-d
assert all(r[-1]==0 for r in eqs) and B.shape==(N,d)
assert not np.any(np.asarray([r[:-1] for r in eqs],dtype=object)@B)
assert all(any(b[j]!=0 and sum(x!=0 for x in b)==1 for b in B)for j in range(d))
def val(at,j,c):
 k,sg=by[at][c,j];return sg*B[k]
for c in ((1,2),(1,5),(2,1),(2,6)):
 w=val((2,30),1,c)-val((2,30),-1,c)
 h=val((3,33),-1,c)
 assert np.any(h)
 assert np.array_equal(w,3*h) if mode==2 else np.array_equal(2*w,h)
print('PASS mode %d: %d physical coordinates, %d independent literal harmonic/total equations, %d exact rational kernel columns, four projected 230/333 identities.'%(mode,N,len(eqs),d))
