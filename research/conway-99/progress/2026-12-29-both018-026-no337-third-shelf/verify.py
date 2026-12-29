"""Verify the eight independent original-221 certificates and the disjoint shelf count."""
import runpy
from pathlib import Path
p=Path(__file__).resolve().parent
# Execute the unchanged definitions of the previously published, audited upper-envelope proof using runpy instead of importing from cwd.
import sys
if len(sys.argv)==5: helper=Path(sys.argv.pop())
else:helper=p.parent/'2026-12-29-both018-026-no337-upper-envelope'/'verify.py'
assert helper.is_file()
uu=runpy.run_path(str(helper))
from fractions import Fraction as F
from math import ceil,comb
import json
r,k,N,T,G,o,tranche,axes2=[uu[key]for key in 'r k N T G o tranche axes2'.split()]
rates={};count=0
for ff in sorted(p.glob('price-*.json')):
 z=json.loads(ff.read_text());c,cg=map(int,ff.stem.removeprefix('price-').split('_'));assert cg==1 and (c,cg)==(z['B'],z['T'])
 val=F(z['value']);ans=val*o;seen=set()
 for ty,ky,w in z['rows']:
  w=F(w);assert w and (ty,ky)not in seen;seen.add((ty,ky))
  if ty=='i':assert w>0;ans+=w*r[ky]
  else:assert ty=='e';ans+=w*k[ky]
 assert ans==G+c*N;rates[c]=ceil(val);count+=len(seen)
assert rates=={0:43280,165:542694,180:556886,192:567907,210:584438,225:596154,240:604229,270:615196}
print('original-221 G+cN prices',sorted(rates.items()),'terms',count)
pp=runpy.run_path(str(p/'physical.py'));ph=pp['count3']
def calc(n):
 t,hi=tranche(n)
 if t>hi:return (10**20,)
 gl=max(b-c*n for c,b in rates.items());c1=comb(n,2);c2=axes2(t);c3=ph(gl)
 return(c1+c2+c3,n,t,gl,c1,c2,c3)
print('minimum of 3 physical shelves:',min(map(calc,range(225,7217))))
assert count==856 and min(map(calc,range(225,7217)))==(939921,943,56072,387146,444153,375645,120123)
