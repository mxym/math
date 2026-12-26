from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from itertools import product
from collections import Counter
import base64,zlib,json,sys
p=Path(sys.argv[3])/'verify.py';sp=spec_from_file_location('earlier',p);ss=module_from_spec(sp);sp.loader.exec_module(ss)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
B=ss.make34((4,0,0,0,0,30),True);C=Counter();L={};keep=set(json.loads(zlib.decompress(base64.b64decode((Path(sys.argv[4])/'signed.b64').read_bytes()))))
for i,row in enumerate(B):
 z={tuple(x[:2]):x[2]for x in row};u={v:c for v,c in z.items()if dot(v,v)==1}
 hs=[v for v in u if u[v]==3 and u.get(tuple(-w%7 for w in v))==1]
 if hs:
  h=hs[0];regs=[z.get((x,y),0)for x,y in product(range(7),repeat=2)if (x*x+y*y)%7==6 and dot((x,y),h)==3]
  # Three sets 3+3 each; pair of h roots already shares the opposing root, so other tails meet in <=1 each. Across three pairs total only three duplicates.
  # Three sets of size 6 on d1+d2 sites, all containing exactly 3 each. For each shore m, min sum binomial(occupancy,2).
  def minpairs(n):
   if n<3:return 999
   d,r=divmod(9,n);return (n-r)*d*(d-1)//2+r*d*(d+1)//2
  bound=sum(minpairs(a) for a in regs)
  C['31']+=1;C['31raw']+=(i+41275 in keep);C['31rho']+=bound<=3;C['31rhoRaw']+=(bound<=3 and i+41275 in keep)
  if bound<=3:L[i]=regs

assert (len(B),len(keep),C['31'],C['31raw'],C['31rho'],C['31rhoRaw'])==(45031,5855,1081,75,23,0)
print('PASS D triple: 45031 -> 1081 -> 23; all 23 absent from verified shared scalar list')
