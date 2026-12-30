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
for fn,b,bs,nm,obj in [('triangle',210,25,'triU',-L),('joint9',200,25,'joint9',-Z-9*L)]:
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
   _,i,d,h=key.split('/');assert typ=='i'and 27<=int(d)<=30;u=put(int(i),int(h),int(d))
  elif key.startswith('tg/'):
   v0=int(key.split('/')[1]);assert typ=='i';u=N2-(2*v0+1)*N+v0*(v0+1)*o
  else:u=(k if typ=='e'else r)[key]
  row+=w*u
 assert len(row)==221 and row==obj and a and s>=0;terms+=len(seen)
 bounds[fn]=(-y+(bs-23)*a,s,b)
 print('PASS original 221',fn,len(seen),flush=True)
assert terms==315
def cap(nm,g):
 v,s,b=bounds[nm];return floor(v-(g-b)*s)
from itertools import combinations_with_replacement,combinations
assert cap('triangle',250)==6 and cap('triangle',258)<0
for q in range(170,254):
 assert cap('triangle',q+80)<max(0,400-2*q-12)
Q=[sum(1<<i for i in range(7)if (a&(i+1)).bit_count()%2)for a in range(8)]
assert sorted(x.bit_count()for x in Q)==[0]+[4]*7
for p0 in range(7):
 X=[m for m in Q if m>>p0&1];assert len(X)==4
 assert all((u&v).bit_count()==2 for u,v in combinations(X,2))
 remaining=[(i,j)for i,j in combinations(range(7),2)if not any((m>>i)&(m>>j)&1 for m in X)]
 assert len(remaining)==3 and len({i for ij in remaining for i in ij})==6 and all(p0 not in ij for ij in remaining)
num=0;least=None
for b in [0,2,4]:
 for s in combinations_with_replacement(range(1,5),6):
  ds=[8+2*b]+[4*u for u in s]
  for ee in range(4):
   p=16+sum(ds)+ee;q=253-p
   if q<114:continue
   reserve=q+80+10*b
   x=max(0,sum(max(0,2*a-16)for a in ds)-4*ee)
   i=192+sum(16+12*a-a*a+3*max(0,2*a-16)for a in ds)
   gap=i+9*x-cap('joint9',reserve)
   assert gap>0,(b,s,ee,q,reserve,x,i,gap)
   num+=1;least=gap if least is None else min(least,gap)
assert num==1008
print('PASS all five-square cases; four-square simplex, 1008 integer cells, minimum joint gap',least)
print('PASS kw J23 requires a square component of size exactly three, and no component of four or five.')

