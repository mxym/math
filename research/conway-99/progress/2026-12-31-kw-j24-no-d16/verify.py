from pathlib import Path
from fractions import Fraction as F
from itertools import combinations as C
from math import comb,floor,ceil
import runpy,json,sys
P=Path(__file__).resolve().parent
src=Path(sys.argv[1])if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:];e=runpy.run_path(str(src))
S,E,N,U,J,o,r,k,put=[e[t]for t in ('S','E','N','U','J','o','r','k','put')]
L=e['old']['ar']['C339']-231*o-22*J-S-E
rows=[]
for nm,key,goal in [('free','freecspu',-r['cspu']),('triangle','triU',-L)]:
 z=json.loads((P/(nm+'.json')).read_bytes());assert(z['allow'],z['goal'])==('kw',key)
 lo=F(z['floor']);tot=lo*o;seen=set();a=s=0
 for typ,h,w in z['terms']:
  w=F(w);assert typ in ('i','e')and(typ,h)not in seen and w and(typ=='e'or w>0);seen.add((typ,h))
  if h=='Jtarget':assert typ=='e';a=w;row=J-25*o
  elif h=='unused/kw6n':assert typ=='i';s=3*w;row=r['kw6n']-3*138*o
  elif h=='zeroatom1151':assert typ=='e';row=r['atom1151']
  elif h=='equF1':assert typ=='i';row=o-e['old']['Fa']
  elif h=='nativeEP':assert typ=='i';row=S-E
  elif h.startswith('tg/'):
   v=int(h.split('/')[1]);assert typ=='i';row=U-(2*v+1)*N+v*(v+1)*o
  elif h.startswith('scheme/'):
   _,i,d,v=h.split('/');assert typ=='i'and 28<=int(d)<=30;row=put(int(i),int(v),int(d))
  else:row=(r if typ=='i'else k)[h]
  tot+=w*row
 assert len(tot)==221 and tot==goal
 assert len(seen)==(159 if nm=='free'else 163)
 rows.append((-lo+a,s));print('PASS original221',key,len(seen))
(T,s),(V,w)=rows;assert s==0 and w>0
H=floor(T/6);X=lambda reserved:floor(V-(reserved-138)*w)
assert H==281 and X(126+87)==75 and X(281)==72
# All retained oriented 4/4/4 graphs in the two-word atlas, copied as its published base-2^64 keys.
keys=[(0,x)for x in (0,10430979146022720012,108192772028104704,1731084352449675264,180320596840788736,1844333778453921792,2885129549356577536,3068259398399931136,540960755716440000,6402816,8655372090983563200,9196332846636072960)]+[(1,11089670759205417758),(1,9250393634721234974),(2,11152808977013861022)]
matched=[]
for key in keys:
 g=(key[0]<<64)+key[1];ed=lambda i,j:g>>(j*(j-1)//2+i)&1
 W=[set(range(12))-set(range(t,t+4))for t in (0,4,8)]
 isK=[sum(ed(i,j)for i,j in C(sorted(y),2))==16 and any(ed(i,j)*ed(j,k1)*ed(i,k1)for i,j,k1 in C(sorted(y),3))for y in W]
 if sum(isK)>=2:
  matched.append(key);assert all(isK)
  for t in (0,4,8):
   Z=range(t,t+4);assert all(sum(ed(*sorted((i,j)))for j in Z if j!=i)==2 for i in Z)
assert matched==[(2,11152808977013861022)]
assert ceil(F(99*10+33*5-276,7))==126
assert 64*10**2>24*(8*10+2*10*9)
def census(x):
 keep=[]
 for q in range(126,277):
  for r0 in range((276-q)//6+1):
   K=min(r0//2,(276-q-6*r0)//4)+x//8
   R=q+8*29-5*min(29,K)
   if R>H:continue
   t=24*r0-3*x
   if t>6*r0 and (t-5*r0)*(t-6*r0)>2*r0*(14*q-1758):continue
   keep.append((q,r0,R))
 return keep
assert census(75)==[(129,14,281)]
assert (129,14,281)not in census(72)
print('PASS H0<=281, X<=75; only (q,r,reserved)=(129,14,281), forcing X<=72; zero retained.')
