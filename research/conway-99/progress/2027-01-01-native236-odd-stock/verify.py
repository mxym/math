"""Integer/rational replay. Usage: python3 -IB verify.py /path/to/rank38-four-families.zip."""
import sys,zipfile,gzip,json,io,hashlib
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
here=Path(__file__).resolve().parent
exec(compile((here/'rows.py').read_text(),'rows.py','exec'))
class V(tuple):
 def __add__(s,t):return s if t==0 else V(x+y for x,y in zip(s,t))
 __radd__=__add__
 def __mul__(s,t):return V(x*t for x in s)
 __rmul__=__mul__
 def __neg__(s):return -1*s
 def __sub__(s,t):return s+-t
 def __truediv__(s,t):return s*F(1,t)
@lru_cache(None)
def f(z):return F(z)
def vec(a):
 assert len(a)==138;return V([*(f(z)for z in a[:-1]),*([0]*83),f(a[-1])])
zdata=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(zdata).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
zf=zipfile.ZipFile(io.BytesIO(zdata))
def get(n,h):
 d=gzip.decompress(zf.read(n+'.json.gz'));assert hashlib.sha256(d).hexdigest()==h;return json.loads(d)
at=get('atlas','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459')
un=get('unres','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7')
ar={k:vec(v)for k,v in at['native'].items()};ie=dict(at['ie'])
@lru_cache(None)
def source(k):return vec(ie[k])
o=ar['_o'];R={};K={}
pf=json.loads((here/'price.json').read_text());forms={k for _,k,_ in pf['weights']}
for k in forms:
 if k in ie:R[k]=source(k)
for t in un:
 for ty,b in [('i',R),('e',K)]:
  for lab,terms,_ in t[ty]:
   k=str(lab)
   if lab[0]!='color' or k not in forms:continue
   v=sum((F(a)*source('atom'+i) for i,a in terms.items()),0*o)
   if k in b:assert b[k]==v
   b[k]=v
B=make(ar,{k:source(k)for k in ('atom770','atom3803')},o);N=ar['G018']/2;T=B['T'];E=B['E'];J=B['Hoff'];U=ar['C028']/2-6*T+E
for q in ('016','026','121','230'):K['missingU'+q]=ar['U'+q]
th=693*source('atom3803');psi=295218*source('atom912')-96*T+10*E
trueEdges=693*source('atom486')-26*T+6*E+2*th+4*psi
qq=ar['C042']/2-5107*o-560*T+132*E-14*th-27*psi-1155*J
K['eqpsi']=psi-8316*source('atom3090');R['Psi']=psi;R['rawedgebase']=qq-140*U+3*trueEdges
R['fn1']=2*o-ar['G014']
R['isoFloor']=99*ar["nonneg('C', (-2, 36, -1))"]-1386*source('atom486')-48*T-B['K236']
val=F(pf['rhs']);rem=N-val*o;seen=set();nonzero={}
for ty,k,m in pf['weights']:
 w=F(m);assert (ty,k)not in seen and (ty=='e' or ty=='i'and w>0) and w;seen.add((ty,k))
 rem-=w*(R if ty=='i'else K)[k];nonzero[ty,k]=w
assert len(N)==221 and not any(rem) and len(seen)==93
assert val==F(2278975,4089) and nonzero['i','fn1']==F(4047,6815)
miss={k for ty,k in seen if k.startswith('missingU')}
assert miss=={'missingU016','missingU026','missingU121','missingU230'}
assert all(nonzero['e',k]<0 for k in miss)
ceil=lambda x:-(-x.numerator//x.denominator)
print('PASS 221/221 exact native-236 double census; 93 distinct original-price terms; threshold',val)
for Fano,want in [(0,559),(1,558),(8,550)]:
 t=val+nonzero['i','fn1']*(2-2*Fano);assert ceil(t)==want,(Fano,t);print('F<=',Fano,': N>=',want)

