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
pf=json.loads((here/'joint.json').read_text());forms={k for _,k,_ in pf['weights']}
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
# Reconstruct the single simultaneous certificate, not a sum of separately optimal rows.
val=F(pf['rhs']);wT=F(188137,21700);wJ=F(441043,5425);wQ=F(679,3100)
rem=N-wT*T-wJ*J-wQ*B['Q446']-val*o
used={}
for ty,k,x in pf['weights']:
 w=F(x);assert ty in ('i','e') and w!=0 and (ty=='e' or w>0)
 assert (ty,k)not in used;used[ty,k]=w
 rem-=w*(R if ty=='i' else K)[k]
assert len(rem)==221 and not any(rem) and len(used)==44
assert {k for ty,k in used if k.startswith('missingU')}=={'missingU016','missingU026','missingU121','missingU230'}
assert all(w<0 for (ty,k),w in used.items() if k.startswith('missingU'))
coeff=[val,used['i','fn1'],wT,wJ,wQ,used['i','137old'],used['i','atom770']/693,used['i','atom3803']/693,used['i','isoFloor'],used['i','Psi'],used['i','rawedgebase']]
assert [21700*z for z in coeff]==[14992136,25064,188137,1764172,4753,4753,12887,1568,294,2940,196]
from math import ceil
end=[694,692,690,688,685,682,680,679,676]
tab=[]
for f,n in enumerate(end):
 c=14992136+25064*(2-2*f)
 tab.append((f,(21700*n-c)//4753,ceil(F(c+1764172,21700)),ceil(F(c+188137,21700)),ceil(F(c+188137+12887,21700))))
assert tab==[(0,3,775,702,703),(1,5,773,700,701),(2,6,770,698,698),(3,7,768,695,696),(4,4,766,693,694),(5,1,763,691,691),(6,3,761,689,689),(7,9,759,686,687),(8,5,757,684,684)],tab
print('PASS 44 joint tariff terms/221 exact coordinates; F,endpoint (delta+Q cap), H present/T present/E present N floors:',tab)
