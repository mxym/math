from fractions import Fraction as F
from pathlib import Path
import gzip,hashlib,json,sys
data=gzip.open(sys.argv[1],"rb").read()
assert hashlib.sha256(data).hexdigest()=="a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459"
A=json.loads(data);ie=dict(A["ie"]);na=A["native"]
def ix(k): return tuple(map(F,k))
def marks(s):
 return [ix(ie["nonneg('W', "+str((-2,s,i))+")"]) for i in (-1,0,1)]
def mass(s):
 return tuple(F(99,396-s)*(3*a+4*b+3*c) for a,b,c in zip(*marks(s)))
for s in [22,26,28,30]:
 v=mass(s);assert v==ix(na['W2'+str(s)])
 if (9*s-44)%7:assert tuple(344*t for t in v)==ix(na['G2'+str(s)])
for s,k in [(32,'G335'),(34,'G337')]:
 assert (9*s-44)%7
 g=tuple(344*x for x in mass(s));assert len(g)==138
 u=tuple(a-b for a,b in zip(g,ix(na['G335'])))if s==32 else tuple(a-16*b-2*c for a,b,c in zip(g,ix(na['G121']),ix(na['G337'])))
 assert len(u)==138
 print('cost',s,'nonzero raw',sum(bool(i) for i in g),'nonzero unit',sum(bool(i) for i in u))
print('PASS charge-two W/G calibration and raw/unit coordinate reconstruction.')
