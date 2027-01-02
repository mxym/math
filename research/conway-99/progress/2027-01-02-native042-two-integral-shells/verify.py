"""Finite audit over original count rows; seven-component invariant order F,N,U,Delta,I,Q,K."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import ceil,floor,lcm
from itertools import product
import json,runpy,sys
here=Path(__file__).resolve().parent;args=list(sys.argv);arc=Path(args[1]).resolve()
old=Path(args[2]) if len(args)>2 else here.parent/'2027-01-02-native042-746-integral'
one=Path(args[3]) if len(args)>3 else here.parent/'2027-01-02-native042-one-sided'
hist=Path(args[4]) if len(args)>4 else here.parent/'2027-01-02-original137-signed-double-grid'
mat=Path(args[5]) if len(args)>5 else here.parent/'2027-01-02-native339-all-mate-four-loss'
assert sha256((old/'verify.py').read_bytes()).hexdigest()=='83a0b1e9b9b2918f0a2f811c508c1247232a5228058718e82dfdcb4295cf75b3'
sys.argv=[str(old/'verify.py'),str(arc),str(one),str(hist),str(mat)]
h=runpy.run_path(sys.argv[0]);sys.argv=args
a=h['d'];o=a['o'];eq=h['eq'].copy();inc=h['inc'].copy()
eq.update(noH=a['H'],fixPaired=a['P'])
params=['F','N','U','D','I','Q','K']
vs=dict(zip(params,(a[k]for k in ('Fano','N','U','D','I','Q','K'))))
targets={'H222':a['ar']['G222'],'L20':a['ar']['G020']/2}
def identity(z,ww):
 used=set()
 for ty,k,t in ww:
  m=F(t)
  assert ty in ('i','e')and(ty,k)not in used and m and(ty=='e'or m>0);used.add((ty,k))
  rows=inc if ty=='i'else eq
  z-=m*(rows[k]if k in rows else a['row'](ty,k))
 assert not any(z),[i for i,x in enumerate(z)if x]
def irow(aa,b):
 de=lcm(*(x.denominator for x in [*aa,b]))
 return tuple(int(x*de)for x in aa),int(b*de),de
def dot(a,v):return sum(x*y for x,y in zip(a,v))
B=json.loads((here/'prices.json').read_text());planes=[];bands={};signed=[]
for q in B['cuts']:
 aa=list(map(F,q['a']));b=F(q['b']);assert len(aa)==len(params)
 identity(b*o-sum((t*vs[k]for k,t in zip(params,aa)),0*o),q['W'])
 planes.append(irow(aa,b));signed.append(len(q['W']))
for q in B['bounds']:
 aa=[F(q['a'].get(k,0))for k in params];b=F(q['b']);sg=q['sg'];assert sg in(-1,1)and set(q['a'])<=set(params)
 identity(sg*targets[q['key']]-b*o-sum((t*vs[k]for k,t in zip(params,aa)),0*o),q['W'])
 bands.setdefault((q['key'],sg),[]).append(irow(aa,b));signed.append(len(q['W']))
def passbands(x,ret=False):
 rg={}
 for k in targets:
  lo=max(-((-b-dot(a,x))//de)for a,b,de in bands[k,1]);hi=min((-b-dot(a,x))//de for a,b,de in bands[k,-1]);rg[k]=(lo,hi)
  if lo>hi:return False
 return rg if ret else True
def census(f,n):
 _,_,cells=h['cells'](f,n);raw=keep=0;out=[]
 for u,d,i,q in cells:
  ends=h['bounds'](f,n,u,d,i,q)
  for g in range(ends[0],ends[1]+1):
   x=(f,n,u,d,i,q,g);raw+=1
   if any(dot(aa,x)>b for aa,b,den in planes):continue
   keep+=1
   if passbands(x):out.append(x)
 return len(cells),raw,keep,out
if __name__=='__main__':
 print('exact original prices',signed,flush=True)
 assert signed==[39,82,79,75,79,73,18,86,21,82,18,18]
 for f,n,expected in [(0,748,(3,8,0,[])),(1,747,(146,865,19,[]))]:
  result=census(f,n);assert result==expected;print(f,n,result,flush=True)

