"""Exact genuine-125 and 024 union price. Python standard library only."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import runpy,sys,json
p=Path(__file__).resolve().parent
if len(sys.argv)==5: helper=Path(sys.argv.pop())
else:
 assert len(sys.argv)==1
 helper=p.parent/'2026-12-29-both018-026-no337-upper-envelope'/'verify.py'
q=runpy.run_path(str(helper))
r,k,o,ar,L=[q[i] for i in ('r','k','o','ar','L')]
r['actual:u']=344*ar['U127']
z=json.loads((p/'price.json').read_text());assert z['letters']=='!ak'
val=F(z['floor']);acc=val*o;seen=set()
for typ,key,coef in z['rows']:
 w=F(coef);assert (typ,key)not in seen and w;seen.add((typ,key))
 if typ=='i':assert w>0;acc+=w*r[key]
 else:assert typ=='e';acc+=w*k[key]
assert len(o)==221 and len(seen)==75 and acc==344*ar['U125']+L[24]
assert val==F(10064855,2266) and ceil(val)==4442
print('PASS: actual A125 + unoriented L24 >= 4442; 75 terms, 221 exact coordinates.')
