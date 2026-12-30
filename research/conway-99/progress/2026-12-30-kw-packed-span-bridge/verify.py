"""Exact scalar-harmonic perturbation of the published 29/J original-coordinate price."""
from pathlib import Path
from fractions import Fraction as F
import base64,gzip,json,sys
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parent/'2026-12-30-kw-eighteen-dimension-tariffs'
data=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(src.glob('prices-*.b64')))))
z=data['29/J'];fl=F(z['floor'])
q={key:F(v)for ty,key,v in z['terms']if key.startswith('scheme/')}
assert set(q)=={'scheme/7/30/1','scheme/8/29/2','scheme/8/29/4'}
w2,w4=q['scheme/8/29/2'],q['scheme/8/29/4'];assert w2>0 and w4>0 and fl>F(35,2)
d=29;p=F(7,18);s=1-p;u=F(9,20)
def k2(t,v=1):return F(d*t*t-v,d-1)
def k4(t,v=1):return F((d+2)*(d+4)*t**4-6*(d+2)*t*t*v+3*v*v,(d-1)*(d+1))
mx=0
for m in range(2,13,2):
 loc=[w2*(k2(t)-u*k2(t,s))+w4*(k4(t)-k4(t,s))for j in range(8)for t in[F(j,18)]]
 b=min([F(0)]+loc)
 c2=m*(k2(F(1))+k2(2*p-1)+(m-2)*k2(p)-u**2*(2*k2(s,s*s)+(m-2)*k2(F(0),s*s)))
 c4=m*(k4(F(1))+k4(2*p-1)+(m-2)*k4(p)-(2*k4(s,s*s)+(m-2)*k4(F(0),s*s)))
 lo=2*m*(2549-m)*b+w2*c2+w4*c4
 assert fl+lo>17 and -lo<F(13,100)
 mx=max(mx,-lo);print(m,'high axes: loss at most',-lo,flush=True)
assert 28+42+14-56==28 and F(9,7)*F(28,4)==9
for eps,y,dval in [(-1,-1,-1),(1,1,1),(-1,0,-2)]:assert 2*eps-y==dval
print('PASS: maximum price loss',mx,'< 13/100; exact original lower bound',fl,'> 35/2. A native span-028 double is impossible at any 018-active site on J=17 kw.')

