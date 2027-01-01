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

K['endDelta']=R['137old']
def check(pf,sign):
 val=F(pf['rhs']);rem=sign*U-val*o;used={}
 for ty,k,w0 in pf['weights']:
  w=F(w0);assert w and (ty in ('i','e')) and (ty=='e' or w>0)
  assert (ty,k)not in used;used[ty,k]=w
  rem-=w*(R if ty=='i' else K)[k]
 assert len(rem)==221 and not any(rem)
 miss={k for t,k in used if k.startswith('missingU')}
 assert miss=={'missingU016','missingU026','missingU121','missingU230'}
 assert all(used['e',k]<0 for k in miss)
 out=[val,used['i','Nbound'],used['i','fn1'],used['e','endDelta']]
 assert min(out[1:])>0
 print('PASS',sign,len(used),'multipliers, all 221 coefficients; retained rhs,Ncap,Fcap,excess:',*[str(v)for v in out])
 return out
lo=check(pfs[0],1);hi=check(pfs[1],-1)
assert lo==list(map(F,['174014/539','339/539','349/1078','7/44']))
assert hi==list(map(F,['-1471401221/4556167','1035008/4556167','865773/1301762','2643/92983']))
from math import ceil,floor
def interval(n,b,d):
 return tuple(sgn*(val+aa*(691-n)+cc*(2-2*b)+ee*d)for sgn,(val,aa,cc,ee)in [(1,lo),(-1,hi)])
assert 322<interval(691,1,0)[0] and interval(691,1,0)[1]<323
ans=[]
for b in range(9):
 n=ceil(F(3748034,5425)+F(6266,5425)*(2-2*b))
 while ceil(interval(n,b,0)[0])>floor(interval(n,b,0)[1]):n+=1
 ans.append(n)
assert ans==[694,692,690,688,685,682,680,679,676]
print('F=0..8 -> N>=',ans)

# Endpoint integrality, retaining all three positive surplus coefficients.
table=[[(322,2)],[(323,4)],[(323,1),(324,1)],[(324,3)],[(325,2)],
       [(326,0)],[(327,2)],[(327,3),(328,7)],[(328,1)]]
for b,n in enumerate(ans):
 left,right=interval(n,b,0)
 amount=F(3748034+6266*(2-2*b),5425)
 got=[]
 for u in range(ceil(left),floor(right)+1):
  cap=floor(min((u-left)/lo[3],(right-u)/hi[3],(n-amount)/F(679,3100)))
  for d,ok in [(cap,True),(cap+1,False)]:
   i,j=interval(n,b,d)
   assert (i<=u<=j and amount+F(679,3100)*d<=n)==ok
  got.append((u,cap))
 assert got==table[b]
print("PASS integer U and exact surplus caps at all nine endpoints")
