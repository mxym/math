"""Exact original-221 accounting; all lower bounds are literal nonnegative sums."""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import runpy,sys,json
P=Path(__file__).resolve().parent
if len(sys.argv)==1:
 ds=[P.parent/'2026-12-30-kw-native-span-thirteen-plus'/'verify.py',P.parent/'2026-12-30-kw-d12-feedback'/'verify.py']
else:ds=list(map(Path,sys.argv[1:]))
src=ds[0].resolve();sys.argv=[str(src)]+list(map(str,ds[1:]));env=runpy.run_path(str(src))
r,k,o,N,T,J,a,v,put,old=(env[s] for s in ('r','k','o','N','T','J','a','v','put','e'))
raw=old['raw'];assert tuple(raw[770][:2])==(1,'C') and tuple(raw[770][2])==(1,23,1,1)
S=old['ar']['C123']-99*o;E=693*r['atom770'];U=N+2*sum(a.values());count=0
for nm,goal,threshold,sz in [('J',J,17,165),('hiN',-N,-2549,170),('T',T,56774,176)]:
 z=json.loads((P/(nm+'.json')).read_text());assert (z['allow'],z['goal'])==('kw',nm)
 lo=F(z['floor']);val=lo*o;seen=set();assert ceil(lo)==threshold
 for typ,key,mul in z['terms']:
  assert (typ,key) not in seen;seen.add((typ,key));w=F(mul);assert w and (typ=='e' or (typ=='i' and w>0))
  if key=='nativeEP':assert typ=='i';row=S-E
  elif key.startswith('tg/'):
   assert typ=='i';b=int(key.split('/')[1]);row=U-(2*b+1)*N+b*(b+1)*o
  elif key.startswith('scheme/'):
   assert typ=='i';_,i,d,m=key.split('/');assert int(d)==30;row=put(int(i),int(m),int(d))
  elif key=='atleast14':assert typ=='i';row=J-14*o
  else:row=(k if typ=='e' else r)[key]
  val+=w*row
 assert len(val)==221 and val==goal and len(seen)==sz
 if nm=='J': assert ('i','nativeEP') in seen and lo>16
 count+=sz;print(nm,sz,lo,threshold,flush=True)
assert count==511;print('PASS kw J>=17, N<=2549, T>=56774, no J=16, 511 exact terms')

