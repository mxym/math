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
for file,b,nm,obj in [('count',210,'minusJ',-J),('joint',138,'joint6',-Z-6*L)]:
 z=json.loads((P/(file+'.json')).read_bytes());assert(z['allow'],z['goal'])==('kw',nm)
 floor0=F(z['floor']);total=floor0*o;seen=set();g=F(0);s=F(0)
 for typ,key,m in z['terms']:
  assert typ in ('i','e')and(typ,key)not in seen;seen.add((typ,key));a=F(m);assert a and(typ=='e' or a>0)
  if key=='equF1':assert typ=='i';x=o-fano
  elif key=='Jtarget':assert typ=='e' and nm=='joint6';x=J-25*o
  elif key=='zeroatom1151':assert typ=='e';x=r['atom1151']
  elif key=='uniq28':assert typ=='i';x=raw-12*S+2*E-2*b*o;g+=2*a
  elif key.startswith('unused/'):
   kn=key.split('/')[1];v={'kw6n':3,'cspu':6}[kn]
   assert typ=='i';x=r[kn]-v*b*o;s+=a*v
  elif key=='nativeEP':assert typ=='i';x=S-E
  elif key.startswith('scheme/'):
   _,i,d,h=key.split('/');assert typ=='i'and 27<=int(d)<=30;x=put(int(i),int(h),int(d))
  elif key.startswith('tg/'):
   assert typ=='i';j=int(key.split('/')[1]);x=N2-(2*j+1)*N+j*(j+1)*o
  elif key=='atleast14':assert typ=='i';x=J-14*o
  else:x=(k if typ=='e'else r)[key]
  total+=a*x
 assert len(seen)==156 and len(total)==221 and total==obj and s>0
 bounds[nm]=(b,floor0,g,s)
 print('PASS original 221 certificate',nm,len(seen),flush=True)
def cap(nm,q,h):
 b,y,g,s=bounds[nm];extra=(0,0,23,69,69)[h]
 return floor(-y-(q-b)*g-(q+extra-b)*s)
assert ceil(F(99*comb(5,2)+(550-99*5)*5-300,7))==138
lower=runpy.run_path(str(P/'spectrum.py'))['lower']
tests=(0,1,2,3,4,6,9,12,20,100)
cells=nq=nc=nr=0; gap=None
for q in range(138,301):
 p=300-q;Hs=[h for h in range(5)if q>=9*h+28*comb(h,2)and cap('minusJ',q,h)>=25]
 if not Hs:continue
 assert 2*p>50
 boundspec=[lower(25,p,17,t,300)for t in tests]
 cs={x[1]for x in boundspec};assert len(cs)==1;nc+=sum(cs);nq+=1
 if not sum(cs):continue
 for h in Hs:
  B=cap('joint6',q,h);cells+=1
  for c in range(h+1):
   f=h-c
   for X in range(2*f, (B+9*h+6*f)//6+1):
    rmax=min((3*X+2*c)//9,p//6)
    if rmax<2*c:continue
    tau=X+4*rmax
    il=max(x[0]-t*tau for x,t in zip(boundspec,tests))
    margin=il+6*X-(B+9*h+6*f)
    assert margin>0,(q,h,c,X,rmax,margin)
    nr+=1;gap=margin if gap is None else min(gap,margin)
print('PASS q values / q-h cells / Perron intervals / integer X / minimum strict gap:',nq,cells,nc,nr,gap)
assert nr>0 and gap>0
print('PASS on kw: exactly 25 native Hoffman sets forces native dimension 16; no result here rules out dimension 16.')

