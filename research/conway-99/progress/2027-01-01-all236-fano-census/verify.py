"""Integer/rational replay. Usage: python3 -IB verify.py /path/to/rank38-four-families.zip."""
import sys,zipfile,gzip,json,io,hashlib
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
here=Path(__file__).resolve().parent
src=(Path(sys.argv[2]) if len(sys.argv)>2 else here.parent/'2027-01-01-native236-odd-stock'/'rows.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='c2730d89210f2c7c4dd07a42c799f8069327b17e53947ef32c6186b1d19b840c'
exec(compile(src,'rows.py','exec'))
class V(tuple):
 def __add__(s,t):return s if t==0 else V(x+y for x,y in zip(s,t))
 __radd__=__add__
 def __mul__(s,t):return V(x*t for x in s)
 __rmul__=__mul__
 def __neg__(s):return -1*s
 def __sub__(s,t):return s+-t
 def __truediv__(s,t):return s*F(1,t)
@lru_cache(None)
def frac(z):return F(z)
def vec(a):
 assert len(a)==138;return V([*(frac(z)for z in a[:-1]),*([0]*83),frac(a[-1])])
zdata=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(zdata).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
zf=zipfile.ZipFile(io.BytesIO(zdata))
def get(n,h):
 d=gzip.decompress(zf.read(n+'.json.gz'));assert hashlib.sha256(d).hexdigest()==h;return json.loads(d)
at=get('atlas','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459')

ar={k:vec(v)for k,v in at['native'].items()}; ie=dict(at['ie']);o=ar['_o']
def atom(i):return vec(ie['atom'+str(i)])
def site(q,n,k):
    z=orbit((q,n,k));return 344*ar['nonneg'+str(('W',z))]-343*ar['nonneg'+str(('C',z))]
def shell(q,n):
    return sum((site(q,n,i) for i in values(q,n) if admissible(orbit((q,n,i)))),0*o)
for q,n in [(0,14),(0,28),(1,23),(2,22),(3,39)]:assert shell(q,n)==ar['G%d%02d'%(q,n)]
f=ar['G014'];T=ar['G123']-99*o-7*f;H=ar['G222'];E=693*(344*atom(769)-343*atom(770))
Q=99*site(4,46,1);P=693*(344*atom(3802)-343*atom(3803))
B=T+E-P+21*f;I=ar['G339']-231*o-22*H-Q-B;M=3*I+B+2*(Q-P)
A=99*site(2,36,1);G=shell(2,36);K=G-693*o-17*T-91*f-M
assert K==G-3*ar['G339']+66*H+Q-15*T+2*E-49*f
assert 7*K==A-66*T+2*E-259*f-6*M
assert 7*(4*4+6*3)+21==259 and 7*10+21==91
U=ar['G028']-12*T+2*E-21*f
assert 99*site(0,28,1)==99*site(1,37,2)==14*U+144*T-28*E+210*f
assert 99*site(1,37,3)==85*f and 99*site(1,37,-3)==77*H
assert len(K)==221
print('PASS full rank38 221-column check: shell/point 236 census, Fano 91/259; 028 singles, 137 +2/+3/-3 readouts.')
