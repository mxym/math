"""Independent finite differences, local pair shapes and exact 221 zeroth / first moment. Standard library."""
from math import comb
from itertools import combinations,product
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import gzip,json,zipfile,sys
here=Path(__file__).resolve().parent
exec((here/'histogram.py').read_text())
for k,g in enumerate([0,0,0,0,9]):
 assert sum(C[i][j]*comb(13-3*i-j,k)for i in range(3)for j in range(3))==g
for n,econ,edge,loss in [(6,0,15,0),(6,1,14,8),(3,0,3,0),(3,1,2,2),(3,3,0,0),(2,0,1,0),(2,1,0,0)]:
 for ed in combinations(combinations(range(n),2),econ):
  E=set(ed);ps=[a for a in combinations(range(n),2)if a not in E]
  assert len(ps)==edge
  assert sum(sum(any(tuple(sorted((z,v)))in E for v in a)for z in range(n)if z not in a)for a in ps)==loss
for i,j in product(range(3),repeat=2):
 s=13-3*i-j;neg=37-4*i-4*j-s
 assert s-neg+2*i-2*j==-11 and s+neg+4*i+4*j==37
# Compare signed clamp to literal nonnegativity for affine 9-cell arrays with both feasible/infeasible examples.
import random
rng=random.Random(127)
for t in range(750):
 a=[[rng.randrange(-25,100) for j in range(3)]for i in range(3)]; a[2][2]=0
 lo,hi=signed_clamp(a);es=[c for c in range(0,100)if min(a[i][j]+C[i][j]*c for i,j in product(range(3),repeat=2))>=0]
 assert es==list(range(lo,hi+1))
s=Path(sys.argv[1]);assert sha256(s.read_bytes()).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
p=Path(sys.argv[2])if len(sys.argv)>2 else here.parent/'2027-01-01-native236-odd-stock/rows.py'
r=p.read_bytes();assert sha256(r).hexdigest()=='c2730d89210f2c7c4dd07a42c799f8069327b17e53947ef32c6186b1d19b840c'
exec(compile(r,'rows.py','exec'))
class Vec(tuple):
 def __add__(s,t):
  if not isinstance(t,(tuple,list)):
   if t==0:return s
   raise TypeError(t)
  return Vec(x+y for x,y in zip(s,t))
 __radd__=__add__
 def __mul__(s,t):return Vec(x*t for x in s)
 __rmul__=__mul__
 def __neg__(s):return s*(-1)
 def __sub__(s,t):return s+(-t)
 def __truediv__(s,t):return s*F(1,t)
from functools import lru_cache
@lru_cache(None)
def rat(x):return F(x)
def vec(v):
 assert len(v)==138
 return Vec([*(rat(x)for x in v[:-1]),*([0]*83),rat(v[-1])])
with zipfile.ZipFile(s)as z:
 raw=gzip.decompress(z.read('atlas.json.gz'))
 assert sha256(raw).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
 a=json.loads(raw);ar={k:vec(v)for k,v in a['native'].items()};base=dict(a['ie'])
o=ar['_o'];zero=0*o
def atom(n):return vec(base['atom'+str(n)])
B=make(ar,{'atom770':atom(770),'atom3803':atom(3803)},o);T=B['T'];E=B['E'];H=B['Hoff'];Q=B['Q446'];P=B['Paired'];I=B['GI'];K=B['K236'];U=ar['C028']/2-6*T+E
D=B['C137']-28*U-129*T+27*E-154*H-K
def val(k):return ar['nonneg'+str(('C',orbit((1,37,k))))]
n=census(T,E,H,Q,P,I,K,U,D,693*atom(486),8316*atom(2837),zero)
assert all(len(row)==221 for nr in n for row in nr)
z=moment(n,H,0)-B['C137']
assert not any(z)
fl=lambda i,j:sum((i(p,q)*n[p][q]for p,q in product(range(3),repeat=2)),zero)+j*77*H
assert fl(lambda p,q:p,0)==99*val(2)
assert fl(lambda p,q:q,0)==99*val(-2)
assert 77*H==99*val(-3)
assert moment(n,H,1)==99*val(1)
m2=4158*atom(63)+693*atom(786)-moment(n,H,2)
m3=98406*atom(1490)+49896*atom(1746)+8316*atom(2676)+231*atom(3638)-moment(n,H,3)
print('PASS 9 double cells + triple class, 7 local families; 750 integer clamps; binomial kernel [0,0,0,0,9].')
print('Full original 221: 5 independent coordinate marginals; new degree-2/3 necessary equalities have nonzero coefficients:',sum(map(bool,m2)),sum(map(bool,m3)))

