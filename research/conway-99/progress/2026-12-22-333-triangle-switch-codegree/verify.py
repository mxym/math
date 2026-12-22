from pathlib import Path
import sys,json,tarfile,gzip,hashlib
from itertools import product
from fractions import Fraction as F
with tarfile.open(sys.argv[1])as f:raw=f.extractfile('atom-index.json.gz').read()
assert hashlib.sha256(raw).hexdigest()=='451e82aa13bba491dbf673dd2af61c13caaa0e658ac9312c3d59cc3fa9cf3431'
j=json.loads(gzip.decompress(raw))['raw'];assert j[3953]==['T3','W',[-3,33,1,1,1]] and ['T3','C',[-3,33,1,1,1]]not in j and (9*33-11*9)%7!=0
assert 1386*344//12==39732 and 66-36-36+18==12 and 99-(66-12)==45
for r in range(1,34):
 if (18*r)**2<=45*(18*r+3*r*(r-1)): assert r<=3
assert (18*3-3*3)==45
N=[12,18,24,36,9];sv=[0,1,0,0,0];deg=[0,4,3,2,4];cd=[2,1,1,0,0]
v=[3*w-d+2 for w,d in zip(sv,deg)];Fv=[(a-b)//2 for a,b in zip(cd,v)]
assert Fv==[0,0,1,0,1] and sum(k*n for k,n in zip(Fv,N))==33 and sum(a*b for a,b in zip(N,deg))==18*14
cap=lambda d:(d*d+2*d-3*(d%2))//4 if d>=2 else 0
for a,b in product(range(25),repeat=2):
 d=a+b-((a-b)%7!=0);assert a*b<=cap(d)
for a,b in product(range(26),repeat=2):assert cap(a)+cap(b)<=cap(a+b)
assert cap(34+17+3-51)==3
print('PASS: original atlas denomination, switching covariances, co-degree cap 3, third-same-residue carrier, signed loss arithmetic.')

assert 33+6+12+99-2*66==18
assert 42*3==126 and 126-14*4<72<=126-14*3
assert [e for e in range(4)if (27+e)%2==0]==[1,3] # positive even degrees cannot give one edge
assert 2*(6*12+9*3)-3*(6*33)+4*99==0
for t in range(4):assert 33-3+7*t-18==12+7*t
