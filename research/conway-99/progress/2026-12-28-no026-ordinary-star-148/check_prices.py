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
_,_,_,_,_,_,b,x,_,_,_=f['replay'](source,base,None)
D,N,B,T,g=[z[k] for k in ('D','N','B','T','g')]
d2=D+2*sum(b.values())
tr=256*D+2*sum(j*j*q for j,q in b.items())
K['noSix']=b[6];R['Npos']=N-o;R['D432s']=432*D-d2;R['b3true']=T-b[3]
for t in (120,150):R['psd44/'+str(t)]=tr-32*t*D+44*t*t*o
R['pencil18']=24948*o+x[6]-96*D
R['pencil18coarse']=8316*o+9*N-32*D
R['activeVariance']=1386*o-g/2-F(32,15)*D+F(64,25*2079)*d2
R['D148sq']=148*D-d2; R['doubleReal']=2772*o-8*D-g
for name,wanted in [('45',90967),('30',87244),('1',3234)]:
 c=json.loads((P/('price'+name+'.json')).read_text());v=F(c['value']);r=0*o; used=set();ni=0
 for typ,k,q in c['rows']:
  q=F(q);assert q and (typ,k) not in used;used.add((typ,k))
  if typ=='i':assert q>0;ni+=1;r+=q*R[k]
  else:assert typ=='e';r+=q*K[k]
 assert len(o)==221 and r==B+int(name)*N-v*o and -(-v.numerator//v.denominator)==wanted
 print('PASS','B+'+name+'N','221 coordinates;',len(used),'terms;',ni,'positive;',v,'ceiling',wanted)
