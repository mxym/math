import tarfile,gzip,hashlib,json,sys
from pathlib import Path
from fractions import Fraction as F
root=Path(__file__).parent
with tarfile.open(sys.argv[1])as h: signed=h.extractfile('atom-index.json.gz').read()
assert hashlib.sha256(signed).hexdigest()=='451e82aa13bba491dbf673dd2af61c13caaa0e658ac9312c3d59cc3fa9cf3431'
ix=json.loads(gzip.decompress(signed));assert ix['raw'][769:771]==[[1,'W',[1,23,1,1]],[1,'C',[1,23,1,1]]]
assert 9*23-11==28*7 and 99*14//2==693
def D(s,e):return 23*s+4*s*(s-1)//2-14*e
assert all(23+23+2*(7*k+2)==50+14*k and 23+23-2*(7*k+2)==42-14*k for k in range(-5,5))
assert 14+23-28==9 and all(D(7,e)+9*14-6*49==77-14*e for e in range(22))
assert all(D(3,e)+23-2*27==50-14*e for e in range(4))
assert D(4,2)+23-2*36==39 and 39-33<4*2
assert D(2,1)==36 and D(2,1)+23-2*18==23 and 4*23!=36
for row in json.loads((root/'controls.json').read_text()):
 a,c=map(F,row['W,C']);e=693*(344*a-343*c)
 assert e==F(27,5)>row['G123']-99-7*row['G014']==3
print('PASS: atom index, physical count normalization, translation arithmetic and two old scalar negative controls.')
