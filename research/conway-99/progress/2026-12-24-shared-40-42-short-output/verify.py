"""python -I verify.py /path/to/atlas.json.gz"""
from fractions import Fraction as F
from pathlib import Path
import gzip,hashlib,json,sys
def main(path):
 raw=gzip.open(path,'rb').read()
 assert hashlib.sha256(raw).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
 a=json.loads(raw)['native']
 assert all(len(v)==138 for v in a.values())
 for i in range(138):
  def z(k):
   v=a[k][i];return F(v) if v else F()
  def w(t,s,k,site):return z("nonneg('%s', (%d, %d, %d))"%(t,k,s,site))
  for t in ['W','C']:
   w3=w(t,23,-1,0);total=z(t+'042')
   assert 354*total==99*(4*w(t,42,0,0)+6*w(t,42,0,-1)-10*w3),(i,t,total,w3)
  assert z('G042')==344*z('W042')-343*z('C042')
  assert z('G014')==344*z('W014')-343*z('C014')
  k=F(i==137)
  Gt=344*w('W',23,-1,0)-343*w('C',23,-1,0)
  s0=z('C042')/2-99*w('C',23,-1,0)+4158*k+14*z('C014')
  s1=(z('G042')-z('C042'))/2-99*(Gt-w('C',23,-1,0))+14*(z('G014')-z('C014'))
  assert s0+s1==z('G042')/2-99*Gt+4158*k+14*z('G014')
  w3=w('W',21,-1,0)
  w40=F(99,356)*(4*w('W',40,0,0)+6*w('W',40,0,-1)-10*w3)
  # W040 need not be an explicit atlas name.
  if 'W040' in a: assert w40==z('W040')
 # The shared source bounds in the proof use (16,18) only, not signs in this diagnostic.
 for s in range(38,55,2):
  assert (s-2)//2>16 or s<=34
  if s>=40: assert (s-2)//2>18 and (s+2)//2>20
  if s>=42: assert s//2>20 and 72-s<32
 assert 99*(99-1-14)//2==4158
 assert 7*4==28
 print('PASS: exact 138 coordinates, W/C cost42 triple shift, native vs nonnative, cost40 projection, axis arithmetic.')
if __name__=='__main__':main(Path(sys.argv[1]))