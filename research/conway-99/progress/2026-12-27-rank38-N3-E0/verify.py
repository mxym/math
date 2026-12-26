from fractions import Fraction as F
from pathlib import Path
import hashlib,runpy,sys
# Restrictions of the cited 221-coordinate prices to N=3,E=2,U=3,g=2772,w=-224:
# At maximum L in each relevant range, V decreases if U rises, g falls, or w rises.
def v(D,L,U=3,g=2772,w=-224):
 return F(1150,247)-F(164,247)*(U-3-20)-F(49,684)*w+F(3388,247)*(D-386)-F(15533,4446)*2+F(1400,247)*(L-9)+F(66135,494)-F(414,247)*(2772-g)
def crange(D,L,U=3,g=2772,w=-224):
 lo=F(40809,112)+F(355,5488)*(2772-g)+F(193,2744)*(U-19)+F(17,8064)*w-F(197,392)*(D-386)+F(3361,4032)*2+F(191,196)*(L-8)-F(165155,21952)
 hi=F(196725,539)-F(4247,7546)*(2772-g)-F(1345,7546)*(U-19)-F(137,5544)*w+F(227,49)*(D-386)-F(1315,2772)*2+F(1669,539)*(L-8)+F(642875,15092)
 return lo,hi
assert v(377,1)==-F(11741,1482) and v(376,4)==-F(6869,1482)
lo,hi=crange(376,5)
assert (lo,hi)==(F(23643241,65856),F(16272239,45276)) and 359<lo<=hi<360
assert [k for k in range(10)if 640*376+167*k<=241560]==list(range(6))
assert [k for k in range(10)if 640*377+167*k<=241560]==list(range(2))
if len(sys.argv)>1:
 p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='1bab6445e8328100e59b314c41dd88a38ff994754e0e7849c5759680919cd341'
 m=runpy.run_path(str(p))
 for d in (376,377):
  for l in range(6 if d==376 else 2):
   assert not m['scan_l'](3,d,l,2,-224)
   for u,g,w in [(3,2772,-224),(4,2770,-223)]:
    b=m['base'](3,d,2,l,w,u,g); assert crange(d,l,u,g,w)==(m['val'](m['spec']['lo'],b),-m['val'](m['spec']['hi'],b)) and v(d,l,u,g,w)==m['boundV'](3,d,l,2,u,g,w)
print('PASS: all eight N=3,E=2 residual shelf cells excluded; hence every N=3 native 123 has independent positives.')
