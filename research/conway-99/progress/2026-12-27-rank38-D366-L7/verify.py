"""Two residual integer-layer audits; run using the cited frozen global 221-phase source."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,gzip,base64,hashlib
src=Path(sys.argv[1]).read_bytes();data=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='2053de83cbe6417a21587d3c98060fd6c678312b94bcc9166778fe8582e97798'
assert hashlib.sha256(data).hexdigest()=='bae931b389626b2072ab5270db333a66ca4d1cb457b03da7132ec10ea0483c01'
# The parent has already certified all 221-coordinate signed price identities. Recreate exactly their affine coefficients.
ns={'__name__':'frozen_phase'};exec(compile(src,'frozen_phase.py','exec'),ns)
dI={'physicalW','truepay','121all'};dE={'ALLU','Nfield','Dfield','LF','Edata','rawC','noI','noH','noQ','CGt1','saturated'}
cut={}
for tag,v in json.loads(data).items():
 rec=json.loads(gzip.decompress(base64.b64decode(v))); price={'k':F(rec['v'])}
 for typ,s in [('i',dI),('e',dE)]:
  for nm,c in rec[typ]:
   if nm in s:price[nm]=F(c)
 cut[tag]=price
expected={366:{6:(5,None),7:(39,12),8:(132,17)},367:{4:(10,4),5:(67,15),6:(195,21),7:(425,32),8:(790,37)}}
for d in (366,367):
 for l in range(9):
  c=ns['scan_l'](2,d,l,2,-224);us=set()
  for u,g,k in c:
   if u not in us and ns['boolcheck'](cut,2,d,l,2,u,g,k):us.add(u)
  n,v=expected[d].get(l,(0,None));assert len(c)==n and us==(set(range(2,v+1))if v is not None else set())
  if c:print(d,l,len(c),sorted(us),flush=True)
print('PASS: D366 only L=7(U<=12) or 8(U<=17); D367,L4 requires U<=4; U counts all genuine charge-one 123 fields.')
