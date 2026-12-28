from pathlib import Path
from fractions import Fraction as F
import runpy,json
P=Path(__file__).resolve().parent
val=runpy.run_path(str(P/'spectrum.py'))['run']()
data=json.loads((P/'kernel.json').read_text());rows=[(tuple(t),c)for t,c in data['kernel']]
assert len(rows)==52 and all(isinstance(c,int) and c>0 and val(t,4,4,0,7)==1 for t,c in rows)
assert len(set(t for t,c in rows))==len(rows)
X=[(k,u,r,t) for k in range(1,5) for u in range(k+1) for r in range(18,33-u)
   if abs(26-r-F(14*u+7*k,8))<=F(31,2) for t in [(26-r)%7]+([7]if(26-r)%7==5 else[8]if(26-r)%7==2 else[])]
assert len(X)==240
z={x:sum(c*val(t,*x)for t,c in rows)for x in X}
s=-max(y for x,y in z.items()if x[2]<=30);assert s>0
assert 1+sum(c for t,c in rows)/s<=F(data['diag'])
for (k,u,r,t),y in z.items():
 uplus=F(data['cost31'][str((u,t))]) if r==31 else F(data['b'])+F(data['e'])*(k-1) if r==32 else 0
 assert 1+y/s<=uplus
print('PASS 52 positive exact PSD terms, 240 actual-root necessary pair relations, diagonal <=',data['diag'])
