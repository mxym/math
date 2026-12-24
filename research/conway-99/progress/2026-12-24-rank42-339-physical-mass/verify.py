"""Verify literal rank-42 339 and 446 masses using the pinned 80-row source.
Run python -I -B verify.py rank42-one-fano-rich.tar.gz (standard library)."""
import hashlib,io,sys,tarfile,types
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b'
T=tarfile.open(fileobj=io.BytesIO(b))
def src(f):return T.extractfile(next(n for n in T.getnames()if n.endswith('/'+f))).read().decode()
fl=types.ModuleType('flint');sys.modules['flint']=fl;fl.fmpq_mat=None
for f in ('short_shell_moments','higher_moments'):
 mod=types.ModuleType(f);sys.modules[f]=mod;mod.__file__='/unused/'+f+'.py'
 exec(src(f+'.py').split('if __name__')[0],mod.__dict__)
from higher_moments import rows
r=rows()
for z in r:
 for t,s,m in [((1,25),(0,16),8),((1,27),(0,18),9),((1,27),(2,26),2),((0,26),(1,21),8)]:
  z[s]=z.get(s,0)-m*z.get(t,0)
def basic(k):
 a,t=k
 return (t>=11*abs(a)and(t-a)%2==0 and not(a==0 and 0<t<14)and
  not(abs(a)==1 and t<=19)and not(abs(a)==2 and t==24)and
  (abs(a),t)not in {(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,26),(3,37)})
keys=sorted({k for z in r for k in z if basic(k)})
def den(k):
 a,t=k;return 1 if(9*t-11*a*a)%7==0 else 8
def simp(row):
 d=lcm(*(x.denominator for x in row));v=[int(d*x)for x in row];s=gcd(*v)
 return [x//s for x in v]if s else v
def reduce(row,base):
 v=simp(row)
 for j,r in sorted(base.items()):
  if v[j]:
   a=v[j];b=r[j];v=simp([b*x-a*y for x,y in zip(v,r)])
 return v
base={}
for z in r:
 v=reduce([F(z.get(k,0),den(k))for k in keys],base)
 if any(v):base[next(i for i,a in enumerate(v)if a)]=v
assert (len(r),len(keys),len(base))==(80,45,38)
targets=[
 {(3,39):1,(3,33):-1,(0,0):-114,(1,23):-5,(2,22):-8},
 {(4,46):1,(0,0):-432,(0,14):-9,(1,23):-4,(4,44):-1}]
for t in targets:assert not any(reduce([t.get(k,0)for k in keys],base))
for M,S in [(2,1),(3,0)]:
 N=524;B=2
 g=N+609+35*B+5*S+8*M;d=828+37*B+4*S
 print('N524',M,S,'G339,G446,unit339 minus negative-apex446',g,d,g-22*M-d)
print('80 native rows, 45 retained columns, rank 38: both literal identities PASS')