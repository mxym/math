import sys,io,tarfile,base64,types
from pathlib import Path
from fractions import Fraction as F
import sympy as sm
f=types.ModuleType('flint');f.fmpq_mat=None;sys.modules['flint']=f
import hashlib
b=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(b).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b';archive=tarfile.open(fileobj=io.BytesIO(b))
def source(f):return archive.extractfile(next(n for n in archive.getnames()if n.endswith('/'+f))).read().decode()
for fn in ('short_shell_moments','higher_moments'):
 mod=types.ModuleType(fn);sys.modules[fn]=mod;mod.__file__='/tmp/'+fn+'.py';exec(source(fn+'.py').split('if __name__')[0],mod.__dict__)
S={};s=source('hoff-source.py').split('def main():')[0]
exec(s,S);S['illegal']={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,37)}
from collections import Counter
from itertools import product
from math import gcd
K=sorted(set().union(*(S['projections'](sh,n)for sh in [None,*S['SHIFTS']]for n in (1,2,3)),*S['rows']()));K=[at for at in K if S['basic'](*at)]
R=[];tags=[]
def put(row,b=0,tag=''):
 v=[int(row.get(k,0))for k in K]+[-b];gg=gcd(*v)
 if gg:R.append([int(i//gg)for i in v]);tags.append(tag)
for i,ro in enumerate(S['rows']()):
 r=ro.copy()
 for t,s,m in [((1,25),(0,16),8),((1,27),(0,18),9),((1,27),(2,26),2),((0,26),(1,21),8)]:r[s]=r.get(s,0)-m*r.get(t,0)
 put(r,0,('raw',i))
for at,n in [((0,0),1)]:put({at:1},n,('stock',at))
put({(2,22):6,(2,32):1,(3,35):1},313,('joint',0))
H=[tuple(int(i==j)for i in range(4))for j in range(4)]+[(1,2,3,1),(1,-1,1,-2),(2,-1,1,2),(0,1,0,1),(1,0,1,0),(1,1,-1,-1)]
for sh in [None,*S['SHIFTS']]:
 WT=[S['projections'](sh,i) for i in (1,2,3)]
 sc=1 if sh is None else 3
 for h in H:

  z2=9*S['dot'](h,S['times'](S['GRAM'],h))
  for d in (2,4,6,8,10,14):
   rr=[]
   for n,pro in enumerate(WT,1):
    rr.append({at:(1+int(at[0]!=0))*sum(S['harmonic'](d,3*S['dot'](w,h)//sc,z2,2*n)for w in wv)for at,wv in pro.items()if at in K})
   for co in ([(48,1,0),(195804,0,1)]if d==2 else[dict([(4,(-151740,-192,1)),(6,(99180,552,1)),(8,(-50220,-432,1)),(10,(22140,312,1)),(14,(2700,72,1))])[d]]):
    put({at:sum(c*z.get(at,0)for c,z in zip(co,rr))for at in K},0,(sh,h,d,co))

FR=[(1,23),(4,44),(3,35),(2,22)]; ix=[K.index(k)for k in K if k not in FR]+[K.index(k)for k in FR]+[len(K)]
A=sm.Matrix(R)[:,ix];Q,piv=A.to_DM().rref();Q=Q.to_Matrix()
print('rank',len(piv),len(K),'free',[(K+[None])[ix[i]]for i in range(len(ix))if i not in piv],flush=True)
W,T,Y,M0=sm.symbols('W t Y M');tag=[W,T,Y,M0,1];mval=dict(zip(FR,tag))
assert len(piv)==len(K)-4
for i,j in enumerate(piv):mval[K[ix[j]]]=-sum(Q[i,-5+k]*v for k,v in enumerate(tag))
print('START')
for k in K:print(k,mval[k])

