from itertools import product
from math import comb
from pathlib import Path
import sys,tarfile,gzip,json
assert [(a,b,c) for a,b,c in product(range(3),repeat=3)if a+b==a+c==b+c==2]==[(1,1,1)]
assert 21*5+2*5**2-14==141
assert 141+4*21-4*45==45
assert 45+23+2*(-21+6)<44
assert 45+46-10+4*(-14+6)<55
assert 3+30+3*4==45 and 3-30-3*2==-33
assert 15*2-6*comb(2,2)==24 and 15*4-6*comb(4,2)==24
assert (141+45-2*(21+30))//4==21
assert 693*12==8316 and 693*72==49896 and comb(99,3)-8316-49896-231==98406
assert (9*45-11*9)%7 and 3*3-4*2-2*3==-5
fn=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
if fn.is_file():
 with tarfile.open(fn,'r:gz')as f:
  raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
  assert raw[1407]==['T0','W',[-3,45,2,2,2]] and not any(x==['T0','C',[-3,45,2,2,2]]for x in raw)
 print('PASS original T0 W atom 1407; no C atom')
print('PASS norm, three isolated-pair zero caps, independence, parity decoding and charge check')
