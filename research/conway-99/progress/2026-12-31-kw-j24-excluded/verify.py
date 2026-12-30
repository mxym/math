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
for fn,b,bs,nm,obj in [('free',126,24,'freecspu',-r['cspu']),('tri',126,24,'triU',-L),('joint9',190,25,'joint9',-Z-9*L)]:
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
 bounds[fn]=(-y+(bs-24)*a,s,b)
 print('PASS original 221',fn,len(seen),flush=True)
assert terms==476
def cap(nm,g):
 v,s,b=bounds[nm];return floor(v-(g-b)*s)
assert bounds['free'][1]==0 and cap('free',126)//6==266 and cap('tri',126)==27
def K(i,w):return sum((-1)**a*comb(w,a)*comb(24-w,i-a)for a in range(max(0,w+i-24),min(w,i)+1))
co=(F(7,40),F(131,1920),F(7,480),F(1,640));arr={w:sum(c*K(i,w)for i,c in enumerate(co))for w in range(0,25,2)}
assert arr[0]==9 and arr[6]==F(21,10)and arr[8]==1 and max(arr[w]for w in range(12,25,2))==0
assert [ceil(128*co[0]-9-h*arr[6])for h in range(5)]==[14,12,10,8,5]
assert 20*comb(2,2)+15*2==50 and ceil(F(50,3))==17
lower=runpy.run_path(str(P/'spectrum.py'))['lower'];ts=(0,1,2,3,4,6,9,12,20,40,100);ng=ni=nv=0;mn=None;hf=[0,0]
for q in range(126,231):
 p=276-q;assert 2*p>48
 spec=[lower(24,p,17,t,180)for t in ts];assert len({x[1]for x in spec})==1
 if not spec[0][1]:continue
 ng+=1;ni+=spec[0][1]
 for h in (0,1):
  m=[14,12][h]
  for c in range(h+1):
   f=h-c
   for x in range(2*f,28+f):
    for a in range(2*c,1+min((3*x+2*c)//8,p//6)):
     t=24*a-3*x
     if t>6*a and (t-5*a)*(t-6*a)>2*a*(14*q-1758):continue
     km=min(a//2,(p-6*a)//4)+x//8
     g=q+8*m-5*min(m,km)
     if g>266:continue
     tau=x+4*a
     il=max(v[0]-t*tau for t,v in zip(ts,spec))
     margin=il+9*x-(cap('joint9',g)+9*h+9*f)
     assert margin>0,(q,h,c,x,a,g,margin)
     nv+=1;hf[h]+=1;mn=margin if mn is None else min(mn,margin)
assert all(hf)and ni>0
print('PASS h bins / q bins / Perron intervals / cases / minimum gap:',hf,ng,ni,nv,mn)
print('PASS kw J24,d17 excluded, and with prior d16 proof: 18<=J<=23.')

