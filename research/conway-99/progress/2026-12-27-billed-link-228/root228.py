from itertools import combinations_with_replacement,accumulate
from fractions import Fraction as F
from fractions import Fraction
from functools import lru_cache
from math import comb
@lru_cache(None)
def states(n):
    best={}
    for s0 in combinations_with_replacement(range(6),n):
        m=n-s0.count(0); S=sum(s0)
        if not m or any(s>=m for s in s0 if s):continue
        P=sum(min(s,m-1-s) for s in s0 if s)
        W=sum(s*(5-s) for s in s0)
        costs=[0]+list(accumulate(sorted(v for s in s0 for v in range(s,35))[:30]))
        for x in range(31):
            if (S+x)%3:continue
            r=(S+x)//3
            if not r or x>r or 3*r-2*x>comb(m,2)-max(0,m-6):continue
            if P<3*(r-x) or W<max(0,13-r)*(r-x)+max(0,9-r)*x:continue
            C=costs[x]+max(0,8*r-144,int(r==18))
            k=(r,x,m)
            if k not in best or C<best[k]:best[k]=C
    return best

price={
(10,3):('53/7','5/14',0,'4905/7'),(10,4):('22/3','5/14',0,'14408/21'),(10,5):('20/3','3/14',0,'4680/7'),
(11,4):('218/25','3/10',0,'18158/25'),(11,5):('218/25','3/10',0,'18004/25'),
(12,5):('325/33','20/33',0,'8183/11'),(12,6):('325/33','20/33',0,'8060/11'),
(13,6):(10,'17/42',0,'15635/21'),(14,7):(10,'13/32','3/32','2975/4')}
assert set(price)=={(h,j) for h in range(10,15) for j in range(h-7,h//2+1)}
assert 30*(comb(9,3)//4)<=744
for (h,j), receipt in price.items():
    t,v,w,want=map(F,receipt)
    assert 0<=t<=10 and w>=0
    def cap(eta):
        return max(F(15*r,2)-c-t*F(r+m,2)+v*(r-2*x)-w*r for (r,x,m),c in states(h-1-eta).items())
    mx=84*t+168*w+((h-2*j)*cap(0) if h>2*j else 0)+2*j*cap(1)
    assert mx==want and mx<745,(h,j,mx)
print('PASS: all nine root prices, 30k-10A-C<=744')
# The published 221-coefficient identity in d0025f38 has the positive row
# (259-D) with the following multiplier. Dropping other nonnegative rows
# yields U <= C0 - q0*(259-D). Optional immutable input hash check below.
den=5249615071054262472021579722018949512283544694238991794794060703499799
C0=Fraction(2539138626979386265937785020714142854752866498992118913878998875384064739,den)
q0=Fraction(16770769379814351127313720933763940572319484235017814675289744492909600,den)
dmax=(99*744+22*(C0-259*q0))/(480-22*q0)
assert 480>22*q0 and 161<dmax<162
import sys
if len(sys.argv)>1:
 import base64,gzip,hashlib,json
 from pathlib import Path
 packed=Path(sys.argv[1]).read_bytes()
 assert hashlib.sha256(packed).hexdigest()=="a7587cfbf22e987199d208f840062e695a3d38101713679a875b7e29aae11e2e"
 rec=json.loads(gzip.decompress(base64.b64decode(packed)))
 assert Fraction(rec['v'])==C0 and Fraction(dict(rec['i'])['uniform/D259'])==q0
print("PASS: original upper price plus its 259-D slack, D<162.")
