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
pfs=[json.loads((here/name).read_text())for name in ('plus.json','ilo.json','ihi.json','qhi.json')]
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


I=B['GI'];Q=B['Q446'];G=B['K236'];dd=3*G+9*I+6*Q-693*source('atom486')
Vp=8316*source('atom2837');M=3*I+Q-Vp;delta=R['137old']
R['137least']=B['C137']-28*U-G
K.update(noT=T,noH=J,I0=I,Q0=Q,FF1=ar['G014']-2*o,NN702=N-702*o)
hh=[Vp,2*693*source('atom486')-2*Vp,28*U-2*693*source('atom486')+Vp,M,G+2*dd-2*M,delta-2*dd+M]
K['moment137_0']=B['C137']-sum(hh,0*o)
assert K['moment137_0']==129*T-27*E+154*J

from math import comb
K['moment137_2']=4158*source('atom63')+693*source('atom786')-sum((comb(i+8,2)*z for i,z in enumerate(hh)),0*o)
K.update(UU323=U-323*o,Ifix=I-48*o)
TAR=[I+Q,I,-I,-Q]
certs=[]
for j,pf in enumerate(pfs):
 K['DeltaStar']=delta-(44 if j==3 else 42)*o
 val=F(pf['rhs']);w={};r=TAR[j]-val*o
 for label,k,z in pf['weights']:
  v=F(z);assert label in ('e','i') and v and (label=='e' or v>0) and (label,k)not in w;w[label,k]=v;r-=v*(K if label=='e' else R)[k]
 assert len(r)==221 and not any(r) and set(k for t,k in w if k.startswith('missingU'))=={'missingU'+s for s in ('016','026','121','230')}
 assert set(k for t,k in w if t=='e' and not k.startswith(("['color'",'missingU')))<=set(('noT','noH','moment137_0','moment137_2','UU323','NN702','eqpsi','FF1','Ifix','DeltaStar'))
 get=lambda k:w.get(('e',k),0)
 # (1,2F-2,U-323,N-702,Delta-42,I-48) in all four rows
 certs.append(tuple(map(F,(val-(2*get('DeltaStar') if j==3 else 0),get('FF1')-w.get(('i','fn1'),0),get('UU323'),get('NN702'),get('DeltaStar'),get('Ifix')))))
sys.path.insert(0,str(here))
from planes import planes
assert certs==planes and [len(p['weights']) for p in pfs]==[95,49,49,43]
print('PASS four exact integer-use affine planes, 236 weights, 221 original coordinates each.')
