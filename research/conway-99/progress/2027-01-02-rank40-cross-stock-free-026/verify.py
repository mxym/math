from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys,json,hashlib,runpy
p=Path(__file__).resolve().parent
up=p.parent/'2027-01-02-rank40-positive-cross-stock'
src=Path(sys.argv[1])if len(sys.argv)>1 else p.parent/'2026-12-25-rank40-four-stock-unrestricted-020'/'verify-pop.py'
def read(p,sha):
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==sha;return b
s=read(src,'81e81b84acc8458b9522577270e0c62529964ca39c83da9518a09bab318d2a12').decode()
assert s.count('R=rows()')==1
scope={};exec(s.split('R=rows()')[0],scope);R=scope['rows']();assert len(R)==1136
read(up/'angular.py','eb892c821354986800462149dc90e083f3971d53c46f466d3504b688040b2ec9');kernels=runpy.run_path(str(up/'angular.py'))['kernels']
def co5(name):
 if name.startswith('sum/'):return 2
 h,i,d=map(int,name[1:].split(':'));return 2*kernels(h,i)[5]*[1,F(5,18),(44*F(5,18)**2-1)/43][d]
expected=[('left','109de550aaa3a1c92b847226f11bf9eb55e94a9b235d4357656574ac45365cfb',F(839567240,1621404070119),F(11783969150,1621404070119)),('right','c9ed0968137ef9f56f4e3476fb9285600cda9d1579240db46129bd8325fa680f',F(34563,51156364),F(34859647,3683258208))]
for fn,sha,c1,c2 in expected:
 ds=json.loads(read(up/(fn+'.json'),sha));ii,ee=[{k:F(v)for k,v in ds[z].items()}for z in 'ie']
 assert [k for k in ii if k.startswith('stock')]==['stock22/6'] and all(k not in ii for k in ('c3','c4'))
 a,b,d=ii['stock22/6'],ii['22cap'],ii['24cap'];theta=40*a+10*b
 H=lambda n,u,v:a*(u+v-n-40)+b*(n-10)
 assert max(H(n,u,v)for n,u,v,y in R if not y)<=0
 k=max(H(n,u,v)/y for n,u,v,y in R if y)
 A5=sum(t*co5(j)for j,t in ii.items()if j.startswith(('sum/','Q')))
 assert min(k+d,A5)>0
 Z=theta/2+max((k+d)*n*(n-1)/2+A5*n for n in range(4))
 assert Z/2-ee['abs:026']==c1 and 4*Z-ee['abs:121']==c2
 print(fn,len(R),'maximal price',k,'angle-five price',A5,'raw 026 price',Z,'=>',c1,c2)
c1,c2=expected[0][2:];assert ceil(1/c1)==1932 and 14<c2/c1<15
print('PASS N026+15N121 >= 1932 without 127/226/230, not requiring absence of 125,228,337')
