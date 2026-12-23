import sys,io,tarfile,base64,types
from pathlib import Path
from fractions import Fraction as F
f=types.ModuleType('flint');f.fmpq_mat=None;sys.modules['flint']=f
import hashlib
b=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(b).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b';archive=tarfile.open(fileobj=io.BytesIO(b))
def source(f):return archive.extractfile(next(n for n in archive.getnames()if n.endswith('/'+f))).read().decode()
for fn in ('short_shell_moments','higher_moments'):
 mod=types.ModuleType(fn);sys.modules[fn]=mod;mod.__file__='/tmp/'+fn+'.py';exec(source(fn+'.py').split('if __name__')[0],mod.__dict__)
from higher_moments import projections,SHIFTS,GRAM,dot,times

from itertools import product
from collections import Counter
from fractions import Fraction as F
import json
Z={};exec(source('hoff-source.py').split('def main():')[0],Z)
Z['illegal']={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,37)}
from functools import lru_cache
basic=Z['basic'];harm=lru_cache(None)(Z['harmonic'])
def anti(x):return min(x,tuple((-r)%7 for r in x))
G=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for t in (1,-1)]
def phase(w,scale,g,a):
 x=tuple((w[i]+5*w[i+1])*pow(scale,-1,7)%7 for i in (0,2))
 y=tuple(v%7 for v in times(g,x));return y if a else anti(y)
S=[None,*SHIFTS]
P={(sh,n):{at:W for at,W in projections(sh,n).items() if basic(*at)}for sh in S for n in (1,2,3)}
def N(n,sh,g,h,k):
 row=Counter();scale=1 if sh is None else 3;v2=9*dot(h,times(GRAM,h))
 for (a,t),ww in P[sh,n].items():
  for w in ww:
   x=3*dot(w,h)//scale
   z=harm(k,x,v2,2*n)
   if z:row[a,t,phase(w,scale,g,a)]+=(1+(a!=0))*z
 return row
def sub(z,x,f=1):
 z=z.copy()
 for k,w in x.items():z[k]+=f*w
 return z
H=[tuple(int(i==j)for i in range(4))for j in range(4)]
H+= [(1,2,3,1),(1,-1,1,-2),(2,-1,1,2),(0,1,0,1),(1,0,1,0),(1,1,-1,-1)]
O=[]
for k in (2,4,6,8,10,14):
 for sh,g,h in product(S,G,H):
  a,b,c=[N(n,sh,g,h,k)for n in (1,2,3)]
  if k==2: O.extend([sub(b,a,48),sub(c,a,195804)])
  else:
   u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[k]
   O.append(sub(sub(c,a,-u),b,-v))
 print('harm',k,len(O),flush=True)

from collections import defaultdict
import numpy as np,math
K=sorted(set().union(*(set(r)for r in O)))
orb=defaultdict(list);[orb[(a,k)].append((a,k,ph))for a,k,ph in K];K2=[at for group in orb.values() for at in group[:-1]];last={at:group[-1]for group in orb.values() for at in group};m=len(K2);print('DIMS',m,flush=True)
q=1000003;bs={};L=[]
for r in O:
 a=[r[at]-r[last[at]]for at in K2];g=math.gcd(*a)
 if not g:continue
 a=[x//g for x in a];v=np.array([x%q for x in a],dtype=np.int64)
 for j in sorted(bs):
  if v[j]:v=(v-int(v[j])*bs[j])%q
 nz=np.flatnonzero(v)
 if not len(nz):continue
 j=int(nz[0]);bs[j]=v*pow(int(v[j]),-1,q)%q;L.append(a)
print('RANKMOD',len(L),flush=True)

assert len(O)==4480 and len(K)==291 and m==241 and len(L)==233
from census import D as DB
D={(a,n,(x,y)):v for (a,n,x,y),v in DB.items()};assert set(D)==set(K)
free=[(3,47,(6,2)),(4,54,(6,2))]+[(3,35,u)for u in ((0,1),(0,6),(1,0),(2,5),(5,2),(5,5))]
assert [D[v]for v in free]==[[int(i==j)for j in range(8)]for i in range(8)]
for vs in orb.values():assert all(sum(D[k][i]for k in vs)==0 for i in range(8))
den=[math.lcm(*(v[j].denominator for v in D.values()))for j in range(8)]
Z={k:[int(x*d) for x,d in zip(v,den)] for k,v in D.items()}
for r in O:
 for j in range(8):assert sum(w*Z[k][j]for k,w in r.items()if w)==0
print('PASS all 4480 rows, rank 233/241, 291 coordinate map, 8 exact independent kernel columns')
