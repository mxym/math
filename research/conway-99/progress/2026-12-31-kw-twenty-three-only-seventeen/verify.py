from fractions import Fraction as F
from pathlib import Path
from math import floor,ceil,comb
import runpy,sys,json
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:]; e=runpy.run_path(str(src))
S,E,N,N2,J,T,o,r,k,put=[e[x] for x in ('S','E','N','U','J','T','o','r','k','put')]
fano=e['old']['Fa']; raw=e['old']['ar']['C028']
one=lambda x:r['nonneg'+str(('C',x))]
C236=sum((one(x)for x in ((-3,39,-1),(-2,36,1),(-2,36,0),(-2,36,-1),(-1,23,1))),0*o)
Z=C236-693*o-17*S;L=e['old']['ar']['C339']-231*o-22*J-S-E
assert e['old']['raw'][1151]==['T0','C',[-5,57,2,2,2]] or tuple(e['old']['raw'][1151][:2])==('T0','C')and tuple(e['old']['raw'][1151][2])==(-5,57,2,2,2)
bounds={}

bounds={};terms=0
for fn,b,bs,nm,obj in [('d15free',145,23,'freecspu',-r['cspu']),('d15tri',145,23,'triU',-L),('d16tri',245,23,'triU',-L)]:
 v=json.loads((P/(fn+'.json')).read_bytes());assert(v['allow'],v['goal'])==('kw',nm)
 y=F(v['floor']);row=y*o;a=F(0);s=F(0);seen=set()
 for typ,key,m in v['terms']:
  w=F(m);assert typ in ('i','e')and(typ,key)not in seen and w and(typ=='e'or w>0);seen.add((typ,key))
  if key=='Jtarget':assert typ=='e';u=J-bs*o;a=w
  elif key=='unused/kw6n' or key=='unused/kw6b' or key=='unused/cbl5':
   kk=key[7:];assert typ=='i';v0={'kw6n':3,'kw6b':3,'cbl5':30}[kk];u=r[kk]-v0*b*o;s+=v0*w
  elif key=='zeroatom1151':assert typ=='e';u=r['atom1151']
  elif key=='equF1':assert typ=='i';u=o-fano
  elif key=='uniq28':assert typ=='i';u=raw-12*S+2*E-2*b*o;s+=2*w
  elif key=='nativeEP':assert typ=='i';u=S-E
  elif key.startswith('scheme/'):
   _,i,d,h=key.split('/');assert typ=='i'and (29 if fn.startswith('d15') else 28)<=int(d)<=30;u=put(int(i),int(h),int(d))
  elif key.startswith('tg/'):
   v0=int(key.split('/')[1]);assert typ=='i';u=N2-(2*v0+1)*N+v0*(v0+1)*o
  else:u=(k if typ=='e'else r)[key]
  row+=w*u
 assert len(row)==221 and row==obj and a and s>=0;terms+=len(seen)
 bounds[fn]=(-y+(bs-23)*a,s,b)
 print('PASS original 221',fn,len(seen),flush=True)
assert terms==507
def cap(nm,g):
 v,s,b=bounds[nm];return floor(v-(g-b)*s)
assert bounds['d15free'][1]==0 and cap('d15free',145)//6==306
assert cap('d15tri',276)==133
assert 114+8*54-5*(139//16+133//8)==426>306
assert cap('d16tri',189)==114
# Deliberately retain all q, without Perron feasibility or an upper gross-reserve cut.
cells=0;least=None
for q in range(114,254):
 p=253-q
 for x in range(115):
  for r0 in range(1+min(3*x//7,p//6)):
   t=23*r0-3*x
   if t>6*r0 and (t-5*r0)*(t-6*r0)>2*r0*(14*q-1584):continue
   K=min(r0//2,(p-6*r0)//4)+x//8
   G=q+200-5*min(25,K);gap=x-cap('d16tri',G)
   assert gap>0,(q,x,r0,K,G,gap)
   cells+=1;least=gap if least is None else min(least,gap)
assert(cells,least)==(153640,2)
print('PASS dimensions 15 and 16 excluded at J=23; 153640 cells, minimum gap 2; conditional dimension 17 remains.')

