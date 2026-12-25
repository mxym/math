from itertools import combinations_with_replacement as pairs
from fractions import Fraction as F
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
def bal(n,s):
 u,t=divmod(s,n);return n*comb(u,2)+t*u
def inter(r,m,a,b):
 return bal(4+2*a,m*a)+bal(4+2*b,m*b)+bal(87-2*r-2*(a+b),m*(25-r-a-b))
def admiss(r,m,a,b):
 return inter(r,m,a,b) <= (11-r)*comb(m,2)
P=list(pairs(range(5),2))
assert [max(comb(m,2)-inter(14,m,a,b)for a,b in P)for m in (7,8)]==[11,7]
assert not any(admiss(10,7,a,b)for a,b in P)
assert [(a,b)for a,b in P if admiss(11,5,a,b)]==[(1,1)]
assert not any(admiss(11,6,a,b)for a,b in P)
# Five disjoint 14-token signed y_i, sums -10; actual upper for common image.
s=-10;lhs=28*14+2*s*s;rhs=F(324*s*s,99)+F(49,25)*(70-F(25*s*s,99))
assert F(lhs-rhs,14)>12
with TemporaryDirectory() as td:
 exe=Path(td)/'check'
 subprocess.run(['c++','-O2','-std=c++17',str(Path(__file__).with_name('shapes.cpp')),'-o',str(exe)],check=True)
 for n,l,g in [(8,7,0),(7,11,0),(6,15,180)]:
  a=list(map(int,subprocess.check_output([str(exe),str(n),str(l)],text=True).split()))
  T=sum(comb(comb(n,2),k)for k in range(l+1));assert a==[n,l,T,g]
  print(f'{T:,} labelled {n}-vertex graphs, surviving Gram types counted with labels: {g}')
print('PASS: physical 028 keys <=7/6, six-key theta form; native reciprocal classes <=6/4 and aggregate rectangle upper (5E10+3E11)/2.')
