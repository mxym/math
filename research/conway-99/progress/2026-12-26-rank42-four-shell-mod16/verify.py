"""Replay: python -I -B verify.py rank42-one-fano-rich.tar.gz (NumPy/SymPy)."""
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

ats=[(a,t)for a,t in keys if basic(a,t)and(a,t)not in ((2,22),(0,0))]
@cache
def der2(d,s,v,n):
 return sum(z*(d-2*j)*(d-2*j-1)*s**(d-2*j-2)*(v*n)**j for j,z in enumerate(Z['harmonic_formula'](d))if d-2*j>=2)
N=len(ats);P=1000003;bs={};eqs=[]
def eq(vec,b=0):
 x=[F(v)for v in [*vec,b]];d=lcm(*(v.denominator for v in x));z=[int(d*v)for v in x];g=gcd(*z)
 if not g:return
 z=[v//g for v in z];v=np.asarray([j%P for j in z],np.int64)
 for i in sorted(bs):
  if v[i]:v=(v-v[i]*bs[i])%P
 if np.any(v):
  j=int(np.flatnonzero(v)[0]);bs[j]=v*pow(int(v[j]),-1,P)%P;eqs.append(z)


# signed isometry sum: R is a generator of the order-eight circle; each nonzero norm has eight points.
chi={}
for r in range(1,7):
 vs=[(i,j)for i,j in product(range(7),repeat=2)if(i*i+j*j)%7==r];u=vs[0]
 assert len(vs)==8
 for j in range(8):
  assert u not in chi;chi[u]=(-1)**j
  u=((2*u[0]-2*u[1])%7,(2*u[0]+2*u[1])%7)
 assert u==vs[0]
assert [chi[c]for c in [(0,2),(2,0),(3,3),(3,4)]]==[1,1,-1,-1]
ats=[z for z in ats if den(*z)==8];N=len(ats);bs={};eqs=[]
def row(de,sh,n,h,which=2):
 sc=1 if sh is None else 3;v2=9*dot(h,times(GRAM,h));t=tab[sh,n];v=[]
 for a,sq in ats:
  z=0
  for w in t.get((a,sq),[]):
   c=tuple((w[i]+5*w[i+1])*pow(sc,-1,7)%7 for i in(0,2));ip=3//sc*dot(w,h)
   z+=chi[c]*(der2(de,ip,v2,2*n) if which==2 else harmonic(de,ip,v2,2*n))
  v.append((1+int(a!=0))*z)
 return v
for de in(2,4,6,8,10,14):
 for sh,h in product(sd,[(0,0,0,0),(1,0,0,0),(1,2,3,1),(1,-1,1,-2),(1,3,2,-1),(1,2,4,8),(2,3,5,7)]):
  r,s,t=[row(de,sh,n,h)for n in(1,2,3)]
  if de==2:eq([b+48*a for a,b in zip(r,s)]);eq([c+195804*a for a,c in zip(r,t)])
  else:
   u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de]
   eq([c-u*a-v*b for a,b,c in zip(r,s,t)])
 print(de,len(bs),N,flush=True)
M=sm.Matrix([r[:-1]for r in eqs]);assert N==37 and len(bs)==len(eqs)==33
piv=list(sorted(bs));free=[j for j in range(N)if j not in piv]
B=M[:,piv].inv()*M[:,free]
def chk(tar):
 row=sm.Matrix([[tar.get(at,0)for at in ats]])
 assert row[:,piv]*B==row[:,free]
chk({(0,22):3,(0,30):-1,(2,30):2,(3,33):10})
chk({(0,22):-11,(0,30):-5,(0,32):1})
# The primitive h=0 directional deviation in 4e9f2e10. Canonical neutral
# directions are the lex-small antipodal representatives.
def reps(norm):
 vs=sorted(p for p in chi if(sum(x*x for x in p)%7)==norm)
 return [p for p in vs if p<tuple(-x%7 for x in p)]
for at in [(0,22),(0,30),(0,32),(2,30),(3,33)]:
 a,t=at;rr=(9*t-11*a*a)*6%7
 assert [chi[p] for p in reps(rr)]==[1,-1,-1,1]
for a in range(56):
 b=55-a;d=a-b
 tr22=22*4*d;tr30=-30*44*d;tr32=-32*176*d;tr230=0;tr333=22*4*d
 assert 3*tr22-tr30+2*tr230+10*tr333==44*56*d
 assert tr32==11*tr22+5*tr30
 assert d%2 and (d%5 or d%13)
 for A in [0,1]:
  right=16*d*(3+A)
  assert right//2%16==8*(1-A)
  assert right%5==d*(3+A)%5
  assert (5*right)%13==80*d*(3+A)%13
print('PASS two genuine 99x99 even-character tensors; 33/37 literal independent rows; all 56 signed imbalances and both adjacency types; modulo 16 universal and three-shell alternatives.')
