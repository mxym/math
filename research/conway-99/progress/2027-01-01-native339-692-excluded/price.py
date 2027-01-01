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
pf=json.loads((here/('demand.json' if len(sys.argv)>3 and sys.argv[3]=='demand' else 'price.json')).read_text());forms={k for _,k,_ in pf['weights']}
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
R['137old']=B['C137']-28*U-129*T+27*E-154*J-B['K236']

K['noT']=T;K['U323']=U-323*o;R['Nbound']=692*o-N
Rraw=693*source('atom486')
d=3*B['K236']+9*B['GI']+6*B['Q446']-Rraw

demfile=here/'demand.json'
if len(sys.argv)>3 and sys.argv[3]=='demand':
 pf=json.loads(demfile.read_text());fits=True
 assert {k for _,k,_ in pf['weights']}==forms
else:fits=False
val=F(pf['rhs']);used={}
rem=(B['GI']-2*d if fits else -d-B['Q446'])-val*o
for ty,k,x in pf['weights']:
 w=F(x);assert ty in ('i','e') and (ty=='e' or w>0) and w and (ty,k)not in used
 used[ty,k]=w;rem-=w*(R if ty=='i'else K)[k]
assert len(rem)==221 and not any(rem)
assert {(a,b)for a,b in used if b.startswith('missingU')}=={('e','missingU'+x)for x in ('016','026','121','230')}
coef=(val,used['i','Nbound'],used['i','fn1'],used['e','U323'],used['i','137old'])
if fits:
 assert len(used)==67 and coef==tuple(map(F,('3264557/105693','2107009/105693','584187/10066','186929/2157','1858/719')))
else:
 assert len(used)==46 and coef==tuple(map(F,('-794288/105693','1035008/105693','288591/10066','92983/2157','881/719')))
print('PASS',len(used),'weights; all 221 coordinates; constant and signed N,F,U,Delta multipliers:',coef)
