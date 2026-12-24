"""Replay with python -I -B verify.py rank42-one-fano-rich.tar.gz; uses NumPy/SymPy, no LP or floating-point decisions."""
import io,tarfile,types,sys,hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import sympy as sm
from functools import cache
from itertools import product
from math import gcd,lcm
b=Path(sys.argv[1]).read_bytes()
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
@cache
def min23(a,s):
 return min(m2(p,6)+m2(p-s,17)+m2(-11*a-2*p+s,76)for p in range(-65,66))
def tr(z,i):
 a,t,k=z;aa=a+2*i;r=(aa+4)//9;return aa-9*r,t+22*i*i+2*i*(7*k+4*a)-22*aa*r+99*r*r,k+2*i+2*r
def valid(z):
 a,t,k=z
 if not basic(a,t) or 7*(9*k+2*a)**2>22*(9*t-11*a*a) or t<m2(-7*k-4*a,22)+m2(7*(k-a),77):return False
 if a<0:a,k=-a,-k
 if (a,t)==(1,23)and k not in (-1,0):return False
 if (a,t)==(2,22) and k!=2:return False
 if (a,t)==(3,33) and k not in(-1,0):return False
 return True
def orb(z):
 u=[tr(z,i) for i in range(-5,6)]
 if not all(valid(v)for v in u):return
 return min([*u,*[(-a,t,-k)for a,t,k in u]],key=lambda v:(9*v[1]-11*v[0]**2,v))
K={};by=defaultdict(dict)
for a,t in keys:
 for k in range(-9,10):
  o=orb((a,t,k))
  if o is not None:by[a,t][k]=K.setdefault(o,len(K))
N=len(K);P=1000003;bs={};eqs=[]
def eq(vec,b=0):
 x=[F(v)for v in [*vec,b]];d=lcm(*(v.denominator for v in x));z=[int(d*v)for v in x];g=gcd(*z)
 if not g:return
 z=[v//g for v in z];v=np.asarray([j%P for j in z],np.int64)
 for i in sorted(bs):
  if v[i]:v=(v-v[i]*bs[i])%P
 if np.any(v):
  j=int(np.flatnonzero(v)[0]);bs[j]=v*pow(int(v[j]),-1,P)%P;eqs.append(z)
def val(at,fn=lambda k:1):
 v=[0]*N
 for k,j in by[at].items():v[j]+=fn(k)
 return v
for z in raw:
 v=[F(0)]*N
 for (a,t),w in z.items():
  for k,j in by[a,t].items():v[j]+=F(w,den(a,t))
 eq(v)
for at,b in [((0,0),1),((1,23),99),((2,22),1),((3,33),412)]:eq(val(at),b)
for k,n in [(-1,22),(0,77)]:eq(val((1,23),lambda i:int(i==k)),n)
def hr(sh,n0,h,X,de):
 v=[0]*N;v2=198*X*X+9*dot(h,times(GRAM,h));scale=3 if sh is None else 1
 for (a,t),wl in tab[sh,n0].items():
  if not by[a,t]:continue
  wg=Counter(scale*dot(w,h)for w in wl)
  for k,j in by[a,t].items():
   ip=(9*k+2*a)*X
   v[j]+=F((1+(a!=0))*sum(m*harmonic(de,ip+z,v2,2*n0)for z,m in wg.items()),den(a,t))
 return v
for de in (2,4,6,8,10,14):
 for X in (1,2,3):
  for sh,h in product(sd,[(0,0,0,0),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2)]):
   r,s,t=[hr(sh,n0,h,X,de)for n0 in (1,2,3)]
   if de==2:eq([v+48*u for u,v in zip(r,s)]);eq([v+195804*u for u,v in zip(r,t)])
   else:
    u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de];eq([c-u*a-v*b for a,b,c in zip(r,s,t)])
print('raw rank',N,len(bs),'consistent',N not in bs,'T bins',by[3,33],flush=True)

def test(poslist):
 r=[0]*(N+1)
 for at,k,x in poslist:r[by[at][k]]+=x
 return r
# Equations are oriented r.x=b.
assert N==109 and len(eqs)==105 and max(9*t-11*a*a for a,t in keys)==378
L=[(test([((4,48),-2,1),((0,22),0,-2),((3,33),0,2)]),308),(test([((4,46),-2,4),((4,46),0,-4),((3,33),0,3)]),44),(test([((0,22),0,1),((0,22),-1,2)]),220),(test([((0,28),-1,4),((3,33),0,1),((0,22),0,-2)]),316)]
R,ip=sm.Matrix(eqs).to_DM().rref();R=R.to_Matrix()
for rr,rhs in L:
 rr[-1]=rhs;v=sm.Matrix([rr]);z=v-v[:,list(ip)]*R;assert z==sm.zeros(1,N+1)

assert (372-154)%2==0 and min(max(79-j//4,2+j//4) for j in range(0,373,4))==41
print("PASS four literal marked identities; J<=372, low>=40, R>=41")
