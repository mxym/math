"""Verify the six exact affine inequalities in the original 221-coordinate normalization. Standard library only; argv[1]=original source.zip."""
from pathlib import Path
import gzip,io,zipfile,hashlib,json,sys
from fractions import Fraction as F
from functools import lru_cache
from math import lcm
here=Path(__file__).resolve().parent
z=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(z).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
rpath=Path(sys.argv[2])if len(sys.argv)>2 else here.parent/'2027-01-01-native236-odd-stock'/'rows.py'
raw=rpath.read_bytes();assert hashlib.sha256(raw).hexdigest()=='c2730d89210f2c7c4dd07a42c799f8069327b17e53947ef32c6186b1d19b840c';exec(compile(raw,'rows.py','exec'))
zf=zipfile.ZipFile(io.BytesIO(z))
def get(n,sha):
 b=gzip.decompress(zf.read(n+'.json.gz'));assert hashlib.sha256(b).hexdigest()==sha;return json.loads(b)
atlas=get('atlas','a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459');un=get('unres','cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7')
class V(tuple):
 def __add__(s,t):return s if t==0 else V(x+y for x,y in zip(s,t))
 __radd__=__add__
 def __mul__(s,t):return V(x*t for x in s)
 __rmul__=__mul__
 def __neg__(s):return -1*s
 def __sub__(s,t):return s+-t
 def __truediv__(s,t):return s*F(1,t)
@lru_cache(None)
def frac(x):return F(x)
def vec(a):
 assert len(a)==138;return V([*(frac(x)for x in a[:-1]),*([0]*83),frac(a[-1])])
ar={k:vec(v)for k,v in atlas['native'].items()};base=dict(atlas['ie']);o=ar['_o']
@lru_cache(None)
def src(k):return vec(base[k])
B=make(ar,{'atom770':src('atom770'),'atom3803':src('atom3803')},o);T=B['T'];U=ar['C028']/2-6*T+B['E'];K0=B['K236'];Q=B['Q446'];I=B['GI'];Delta=B['C137']-28*U-K0
D=3*K0+9*I+6*Q-693*src('atom486');M=3*I+Q-8316*src('atom2837')
var=dict(N=ar['G018']/2,F=ar['G014']/2,U=U,Delta=Delta,d=D,Q=Q,I=I,K=K0,M=M)
closed={'missingU'+q:ar['U'+q]for q in ('016','026','121','230')};closed.update(noT=T,noH=B['Hoff'],noE=B['E'],noPaired=B['Paired'],eqpsi=295218*src('atom912')-96*T+10*B['E']-8316*src('atom3090'))
def rows(t,k):
 if t=='e'and k in closed:return closed[k]
 if (t,k)==('i','rawedgebase'):
  E=B['E'];th=B['Paired'];psi=295218*src('atom912')-96*T+10*E
  return ar['C042']/2-5107*o-560*T+132*E-14*th-27*psi-1155*B['Hoff']-140*U+3*(693*src('atom486')-26*T+6*E+2*th+4*psi)
 if t=='i'and k in base and k.startswith(("('comp'",'atom','nonneg(', "('triWminusC'", "('mark2'",'compat(')):return src(k)
 assert k.startswith("['color'");vs=[]
 for u in un:
  for lab,terms,_ in u[t]:
   if str(lab)==k:vs.append(sum((F(x)*src('atom'+i)for i,x in terms.items()),0*o))
 assert vs and all(v==vs[0]for v in vs);return vs[0]
def verify():
 sizes=[]
 for fn in sorted(here.glob('p*.json')):
  ob=json.loads(fn.read_text());fixed=ob['fixed'];pf=ob['weights'];tot=0*o;seen=set()
  for t,k,s in pf:
   w=F(s);assert t in ('i','e')and w and(t=='e'or w>0)and(t,k)not in seen;seen.add((t,k))
   a=var[k[3:]]-fixed[k[3:]]*o if t=='e' and k.startswith('fix')else rows(t,k)
   tot+=w*a
  assert len(tot)==221 and tot==-o
  sizes.append(len(pf));print(fn.name,len(pf),'weights; exact original residual = -1')
 assert sizes==[36,37,44,34,24,38];print('PASS',sum(sizes),'signed terms')
if __name__=='__main__':verify()

