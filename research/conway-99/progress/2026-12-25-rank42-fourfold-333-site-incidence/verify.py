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
 
 if (a,t)==(2,22) and j not in (-1,0):return False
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
for at,w in [((0,0),1)]:eq(val(at),w)
for j,w in [(3,1)]:eq(val((1,23),lambda b:int(b==j)),w)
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
R,pv=sm.Matrix(eqs).to_DM().rref();R=R.to_Matrix();assert N not in pv
free=[i for i in range(N) if i not in pv]
print('free',free)
# Seek literal integer identity t_p+(integer multiple 4)*(other one or two bins).
E=sm.eye(N+1)[:,free+[N]]
for t,j in enumerate(pv):E[j,:]=sm.Matrix([[-R[t,h]for h in free]+[R[t,-1]]])
n=by[3,33][-1]


# Work only at 2: satisfies integer counts -> congruences on physical basis counts.
eord=[n]+[i for i in range(N)if i!=n]
pp=E[eord,:-1].T.rref()[1];basis=[eord[t]for t in pp]
T=E*E[basis,:].col_join(sm.eye(E.cols)[-1,:]).inv()
D=2**max((int(x.q)&-int(x.q)).bit_length()-1 for x in T)
def norm(x):
 x=x*D
 assert x.q%2
 return int(x.p)*pow(int(x.q),-1,D)%D
C=[[norm(x)for x in row]for row in T.tolist()]
def feasible(M,d):
 if d==1:return True
 M=[[x%d for x in r]for r in M if any(x%d for x in r)]
 if any(not any(r[:-1]) for r in M):return False
 pv=next(((i,j)for i,r in enumerate(M)for j,a in enumerate(r[:-1])if a&1),None)
 if pv is None:
  if any(r[-1]&1 for r in M):return False
  return feasible([[x//2 for x in r]for r in M],d//2)
 i,j=pv;row=M.pop(i);row=[x*pow(row[j],-1,d)%d for x in row]
 return feasible([[(x-r[j]*b)%d for t,(x,b)in enumerate(zip(r,row))if t!=j]for r in M],d)
assert (N,len(pv),D)==(140,125,32)
checks=[feasible([*C,[D//4,*([0]*(len(basis)-1)),(-s*D//4)%D]],D) for s in range(4)]
assert checks==[True,False,False,False]
print('PASS native site ledger: 140 variables / 125 independent equations; exact modulus 32; 333 incidence residues possible:',[i for i,b in enumerate(checks)if b])

