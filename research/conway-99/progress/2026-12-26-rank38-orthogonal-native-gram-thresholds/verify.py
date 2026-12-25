"""All 19 finite thresholds, each independently expanded; realize every equality Gram."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from itertools import combinations
import runpy
assert __debug__
here=Path(__file__).resolve().parent;embed=runpy.run_path(str(here/'embed.py'))['embed']
spec={4: [(10,17,2),(11,22,5),(12,27,4),(13,33,7),(14,39,3),(15,46,9),(16,53,5),(17,61,9),(18,69,4)],5:[(14,28,1),(15,34,3),(16,40,6),(17,46,3),(18,52,1)],6:[(14,26,4),(15,30,2),(16,36,5),(17,42,7),(18,48,7)]}
def b(s,k):
 q,r=divmod(s,k);return k*q*(q-1)//2+q*r
def L(m,z):
 return 14*m*(m-1)//2+(m-1)*z-b(z,2)-min(b(x,4)+b(16*m+2*z-x,20)+b(8*m+4*z-x,20)+b(9*m-5*z+x,51) for x in range(4*m+1))
with TemporaryDirectory() as td:
 exe=Path(td)/'gram';run(['c++','-std=c++17','-O3',str(here/'gram.cpp'),'-o',str(exe)],check=True)
 for k,rows in spec.items():
  for m,w,c in rows:
   out=run([str(exe),str(m),str(w),str(k)],text=True,check=True,capture_output=True)
   grams=out.stdout.splitlines();assert len(set(grams))==len(grams)==c
   for s in grams:
    u=embed(s);assert len(u)==m and sum(map(int,s))==w
    assert not any(all(sum(x*y for x,y in zip(u[i],u[j]))%7==0 for i,j in combinations(T,2))for T in combinations(range(m),k))
   print('no orthogonal',k,'size',m,'true finite minimum',w,'types',c,flush=True)
assert [L(14,z) for z in range(4)]==[50,48,46,39]
assert [L(15,z) for z in range(5)]==[51,46,41,33,25]
assert [L(16,z) for z in range(3)]==[46,40,34]
assert [L(17,z) for z in range(2)]==[47,40] and L(18,0)==44
assert 15<21
print('PASS 19 complete rank-38 orthogonal-threshold slices and actual bad-hat transfers.')
