from fractions import Fraction as F
from math import lcm
from pathlib import Path
import runpy,sys,json
here=Path(__file__).resolve().parent
home=here.parent
import hashlib
for file,sha in [
 ('2027-01-02-native339-gram-interval/census.py','b69a69157d750bcc555c07be554d45e9b30eb843da66971b0eb46aa10ab381db'),
 ('2027-01-02-native339-702-stock-exclusion/planes.py','bc6dce3a3094ddaf01911eef050199dda50e4ef0a54aa00ada974332eb8a434e'),
 ('2027-01-02-native339-two-pivot-stock/affine.py','b199577e84a632f0afacb4b3dcd3cc11fc883dd2646894491e70509b7401ff4b')]:
 assert hashlib.sha256((home/file).read_bytes()).hexdigest()==sha
a=runpy.run_path(str(home/'2027-01-02-native339-gram-interval'/'census.py'))
p=runpy.run_path(str(home/'2027-01-02-native339-702-stock-exclusion'/'planes.py'))
b=runpy.run_path(str(home/'2027-01-02-native339-two-pivot-stock'/'affine.py'))
def c(x):
 x=int(x);return str(x) if abs(x)<10**18 else ('-'if x<0 else'')+'(Z('+str(abs(x)//10**15)+'LL)*1000000000000000LL+'+str(abs(x)%10**15)+'LL)'
def fmt(ls):return '{'+','.join(map(c,ls))+'}'
def out(x):return fmt([x[0],*x[1]])
def rows(x):return '{'+','.join(out(y)for y in x)+'}'
head=''.join('const row '+n+'='+out(a[k])+';\n'for n,k in [('uu0','u0'),('uu1','u1'),('q0','q0'),('i0','i0'),('i1','i1')]);he=a['integralform']([F(3023,77),F(453,539),-F(340,539),F(9,44)])
head+='const row he='+out(he)+';const vector<row>pr='+rows(p['rows'])+',af='+rows(b['p'])+';\n'
def forms():
 out=[]
 for name in sorted(here.glob('p*.json')):
  x=json.loads(name.read_text()); params=x['fixed'];pf=x['weights']
  w={k[3:]:F(t)for m,k,t in pf if m=='e'and k.startswith('fix')}
  if any(v not in names for v in w):raise Exception(w)
  a=(1-sum(w[k]*params[k]for k in w),*(w.get(k,0) for k in names));de=lcm(*(F(v).denominator for v in a));out.append(tuple(int(t*de)for t in a))
 return out
names=('N','F','U','Delta','d','Q','I','K','M');pfs=forms()
planes=pfs;assert all(sum(abs(x)for x in v)<2**104 for v in planes)
head+='const vector<row>pf={'+','.join(fmt(v)for v in planes)+'};\n';Path(sys.argv[1]).write_text(head)

