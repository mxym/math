"""Replay: python -I -B bary.py rank42-one-fano-rich.tar.gz SIGN, SIGN=-1,0,1."""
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
Z['illegal']={(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,26),(3,35),(3,37),(4,44)}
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
 
 if (a,t)==(2,22):return False
 if (a,t)==(1,23)and j not in (-1,0,3,int(sys.argv[2])):return False
 if (a,t)==(3,33) and j not in (-1,0):return False
 return True
def trans(z,l):
 a,t,j=z;s=a+l;c=(s+4)//9
 return (s-9*c,t+23*l*l+2*l*(7*j+2*a)-22*s*c+99*c*c,j+3*l+c)
def orbs(z):
 zs=[trans(z,l)for l in range(-5,6)]
 if not all(valid2(*u)for u in zs):return
 return min([*zs,*[(-a,t,-j) for a,t,j in zs]],key=lambda z:(9*z[1]-11*z[0]**2,z))
K={};by=defaultdict(dict)
for a,t in keys:
 for j in range(-5,6):
  o=orbs((a,t,j))
  if o is not None:by[a,t][j]=K.setdefault(o,len(K))
N=len(K);P=1000003;bs={};eqs=[]
def eq(vec,b=0):
 x=[F(v)for v in [*vec,b]];d=lcm(*(v.denominator for v in x));z=[int(d*v)for v in x];g=gcd(*z)
 if not g:return
 z=[v//g for v in z];v=np.asarray([j%P for j in z],np.int64)
 for i in sorted(bs):
  if v[i]:v=(v-v[i]*bs[i])%P
 if np.any(v):
  j=int(np.flatnonzero(v)[0]);bs[j]=v*pow(int(v[j]),-1,P)%P;eqs.append(z)

def val(at,fn=lambda j:1):
 v=[0]*N
 for j,i in by[at].items():v[i]+=fn(j)
 return v
for z in raw:
 v=[F(0)]*N
 for (a,t),w in z.items():
  for j,i in by[a,t].items():v[i]+=F(w,den(a,t))
 eq(v)
for at,w in [((0,0),1),((2,22),0),((3,33),412),((1,23),100)]:eq(val(at),w)
mark=int(sys.argv[2]); n123={-1:14,0:84,1:0,3:1}; n123[mark]+=1
for j,w in n123.items():eq(val((1,23),lambda b:int(b==j)),w)
def hr(sh,n0,h,Y,de):
 v=[0]*N;v2=252*Y*Y+9*dot(h,times(GRAM,h));scale=3 if sh is None else 1
 for (a,t),wl in tab[sh,n0].items():
  if not by[a,t]:continue
  wg=Counter(scale*dot(w,h)for w in wl)
  for j,i in by[a,t].items():
   ip=(9*j+a)*Y
   v[i]+=F((1+(a!=0))*sum(m*harmonic(de,ip+z,v2,2*n0)for z,m in wg.items()),den(a,t))
 return v
for d in [2,4,6,8,10,14]:
 for Y in (1,2,3):
  for sh,h in product(sd,[(0,0,0,0),(1,2,3,1),(1,-1,1,-2)]):
   r,s,t=[hr(sh,n,h,Y,d)for n in (1,2,3)]
   if d==2:eq([v+48*u for u,v in zip(r,s)]);eq([v+195804*u for u,v in zip(r,t)])
   else:
    u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[d];eq([c-u*a-v*b for a,b,c in zip(r,s,t)])
 print('deg',d,'rank',len(bs),'N',N,flush=True)

R,pv=sm.Matrix(eqs).to_DM().rref();R=R.to_Matrix()
T=sm.Matrix([val((3,33),lambda j:j)]);G=sm.Matrix([val((3,39),lambda j:j)]);H=sm.Matrix([val((4,46),lambda j:j)])
def proof(lhs,c):
 rr=lhs.row_join(sm.Matrix([[c]]));assert rr-rr[:,list(pv)]*R==sm.zeros(1,N+1)
proof(4*G-T,-4*(308+3*mark))
proof(4*H-3*T,-4*(267+2*mark))
print("PASS native barycenters at s_p=",mark,"with",N,"columns",len(pv),"rational pivots")
