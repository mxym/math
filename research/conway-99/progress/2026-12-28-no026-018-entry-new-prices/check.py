#!/usr/bin/env python3
"""Exact verification on 221 ORIGINAL coordinates. No numerical optimizer, no matrix tolerance."""
import base64, hashlib, json, runpy, sys
from fractions import Fraction as F
from pathlib import Path
P=Path(__file__).resolve().parent
if len(sys.argv)==4:
 archive, base, stock=map(Path,sys.argv[1:]); source=archive.read_bytes()
else:
 assert len(sys.argv)==1
 pr=P.parent
 source=base64.b64decode(b''.join(x.read_bytes() for x in sorted((pr/'2026-12-23-rank38-four-family-overlap-2986').glob('rank38-four-families.zip.b64.*'))))
 base=pr/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py'
 stock=pr/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
v=stock.read_bytes();assert hashlib.sha1(b'blob '+str(len(v)).encode()+b'\0'+v).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
f=runpy.run_path(str(stock)); base=base.read_bytes()
R,K,z,o=f['cone'](source,base,'T')
_,_,_,_,_,_,b,_,_,_,_=f['replay'](source,base,None)
D,N,B,g=[z[k] for k in ('D','N','B','g')]
d2=D+2*sum(b.values())
tr=256*D+2*sum(j*j*r for j,r in b.items())
K['noSix']=b[6];R['N≥1']=N-o;R['D433']=433*o-D;R['cardMax']=433*D-d2
R['psd44/160']=tr-32*160*D+44*160**2*o
for name,goal,wanted in [('raw026-only',B+45*N,77225),('M1no26',B+45*N,83940),('M1no26-337',N,3169)]:
 if name.startswith('M1'):R['nog5']=27720*o-32*D-10*g
 if name.endswith('337'):K['abs337']=B
 c=json.loads((P/(name+'.json')).read_text());v=F(c['value']);r=0*o; used=set();ni=0
 for typ,k,q in c['rows']:
  q=F(q);assert q and (typ,k) not in used;used.add((typ,k))
  if typ=='i':assert q>0;ni+=1;r+=q*R[k]
  else:assert typ=='e';r+=q*K[k]
 assert len(o)==221 and r==goal-v*o and -(-v.numerator//v.denominator)==wanted
 print('PASS',name,'221 coordinates;',len(used),'terms;',ni,'positive;',v,'ceiling',wanted)
