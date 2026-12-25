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
# h is the single nonstation 123 (M=0,S=1). Its 6 plus,17 minus and 76 zeros are actual.
def valid2(a,t,j):
 if not basic(a,t):return False
 if (9*j+a)**2>4*(9*t-11*a*a):return False
 if t<min23(a,7*j+2*a):return False
 if a<0:a,j=-a,-j
 if (a,t)==(2,22):return False
 if (a,t)==(1,23)and j not in (-1,0,1,3):return False
 if (a,t)==(3,33)and j not in (-1,0,1):return False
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
 for j in range(-9,10):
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
eq(val((3,33)),412)
for j,w in [(-1,17),(0,76),(1,6),(3,1)]:eq(val((1,23),lambda k:int(k==j)),w)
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
assert (N,len(pv))==(137,128) and N not in pv
def prove(c,b):
 q=[0]*N
 for (a,t,j),x in c.items():q[by[a,t][j]]+=x
 v=sm.Matrix([[*q,b]])
 assert v-v[:,list(pv)]*R==sm.zeros(1,N+1)
prove({(3,33,1):151,(0,22,-1):30,(0,28,-1):38,(1,29,-2):2,(2,28,-1):2,(2,36,-2):42,(2,36,0):2,(3,33,-1):5,(4,46,-1):24,(4,50,-2):2},28652)
prove({(3,33,1):39,(3,33,-1):17,(0,22,-1):20,(0,28,-1):12,(2,36,-2):8,(3,39,-2):24,(3,41,-2):8,(4,50,-2):4},9124)
assert 28652//151==189
out=[]
for q in [-8,-1,6,13]:
 diff=(976-4*q)//7
 out.append((diff,(9124-17*diff)//56))
assert out==[(144,119),(140,120),(136,121),(132,122)]
print("PASS exact native prices: H<=189, 39H+17L<=9124; at norm39 H<=122")

# New eight-term physical-price identity on the same exact 137-column ledger.
prove({(3,33,1):281,(3,33,-1):13,(0,22,-1):27,(0,28,-1):67,(1,29,-2):7,(2,28,-1):7,(2,36,-2):111,(2,36,0):7,(3,43,-2):12,(4,50,-2):1},53464)
from math import comb
for sigma in (0,1):
    QOQ=1-sigma;QOP=36-2*sigma;POO=6+sigma;QOO=81+2*sigma;OOO=107-sigma
    assert sum([QOQ,sigma,QOP,POO,QOO,OOO])==231
    assert 2*sigma+QOP==36 and QOP+2*POO==48
    assert 2*(QOQ+sigma)+QOP+QOO==17*7
    assert 231*36==8316 and (comb(99,2)-693)//2==2079
    assert sum([1-sigma,81+3*sigma,143-3*sigma,6+sigma])==231
    assert 28652-42*(7+sigma)-2*444==27470-42*sigma
    assert 9124-8*(7+sigma)-24*(1-sigma)==9044+16*sigma
    assert 53464-111*(7+sigma)-7*444==49579-111*sigma
    assert (49579-111*sigma)//281==176
    assert [(9044+16*sigma-17*d)//56 for d in [132,136,140,144]]==([121,120,119,117] if sigma==0 else [121,120,119,118])
print("PASS whole-stock physical triangle prices, H<=176, and norm-39 H<=121; neither endpoint excluded")

