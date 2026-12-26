"""Usage: verify.py source.zip base.py /path/to/native-016-contrast/check.py"""
import hashlib,json,runpy,sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil
s=Path(sys.argv[3])
for p,h in [(s,'d553e3fd5144c7afa1c54431e790ccc667c0f1f4b38199d5e3717fdde8e508cd'),(s.with_name('atlas.py'),'3c3eef55e17903da3e4d7e54af4a986ad1bbdf863e8727f5dfe9e0bbda3eac60')]:assert hashlib.sha256(p.read_bytes()).hexdigest()==h
pk=runpy.run_path(str(s));data,base=[Path(p).read_bytes()for p in sys.argv[1:3]]
R,K,_,o=pk['cone'](data,base,'TB')
_,_,ar,D,N,a,b,x,vs,L,_=pk['m'].replay(data,base,None)
R['mixed024real']=L[24]+1386*o-ar['G121']-b[4]
vs20=[(tr,z)for(tr,k),z in vs.items()if isinstance(tr,tuple)and 20 in tr]
sw=sum(tr.count(20)*v for tr,v in vs20);boxes=sum(v for tr,v in vs20);d=Path(__file__).parent
for nm,expr,ans in [('boxes20',boxes,38322),('seven',L[20],7)]:
 c=json.loads((d/(nm+'.json')).read_text());assert c['s']==20
 if nm=='seven':
  assert 9*129**2<=4*(291*129+90) and 9*130**2>4*(291*130+90)
  R.update(ang6frame=291*a[8]+20*vs[((20,20,32),0)]-F(9,4)*(a[8]+2*sw),bounded20axis=129*L[20]-a[8],bounded20pairs=128*a[8]-2*sw,bounded20twice=F(9,2)*L[20]-vs[((20,20,32),0)])
 v=F(c['value'])*o;seen=set()
 for t,k,w in c['rows']:
  w=F(w);assert (t=='i'and w>0)or(t=='e'and w);assert (t,k)not in seen;seen.add((t,k));v+=w*(R if t=='i'else K)[k]
 assert len(v)==221 and v==expr and ceil(F(c['value']))==ans
 print('PASS',nm,len(seen),'rows, all 221 coordinates, integer >=',ans)
