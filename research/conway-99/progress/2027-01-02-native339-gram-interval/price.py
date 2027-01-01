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
pfs=[json.loads((here/name).read_text())for name in ('lower.json','upper.json')]
forms={k for pf in pfs for _,k,_ in pf['weights']}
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
R['fn1']=2*o-ar['G014'];R['Eupper']=T-E;R['Nbound']=691*o-N
R['isoFloor']=99*ar["nonneg('C', (-2, 36, -1))"]-1386*source('atom486')-48*T-B['K236']
R['137old']=B['C137']-28*U-129*T+27*E-154*J-B['K236']

# These rows are identities with their full, signed values retained below.
K.update(T1=T-o, H0=J, E0=E, Ffixed=ar['G014']-6*o,Nfixed=N-695*o)
def check(pf,sgn):
 val=F(pf['rhs']);rem=sgn*U-val*o;w={}
 for t,k,x in pf['weights']:
  y=F(x);assert t in ('i','e') and y and (t=='e' or y>0)
  assert (t,k)not in w;w[t,k]=y
  rem-=y*(R if t=='i' else K)[k]
 assert len(rem)==221 and not any(rem)
 miss={k for t,k in w if k.startswith('missingU')}
 assert miss=={'missingU016','missingU026','missingU121','missingU230'}
 assert {k for t,k in w if t=='e' and not (k.startswith("['color',")or k in miss)}<=set(('T1','H0','E0','Ffixed','Nfixed','eqpsi'))
 return [val]+[w['e',k]for k in ('T1','H0','E0','Ffixed','Nfixed')]+[w['i','137old']]
out=[check(pf,s)for pf,s in zip(pfs,(1,-1))]
assert [len(x['weights'])for x in pfs]==[41,96]
sys.path.insert(0,str(here))
import census
assert out==census.forms
print('PASS 41+96 original signed prices, both 221 coefficients; exact signed (intercept,T-1,H,E,2F-6,N-695,Delta) slopes:',out)
