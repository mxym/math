from pathlib import Path
from fractions import Fraction as F
from math import comb,ceil,floor
from itertools import combinations
import sys,runpy,json
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:];e=runpy.run_path(str(src))
S,E,N,U,J,o,r,k,put=[e[t]for t in ('S','E','N','U','J','o','r','k','put')]
z=json.loads((P/'price.json').read_bytes());assert (z['allow'],z['goal'])==('kw','freecspu')
lo=F(z['floor']);tot=lo*o; seen=set()
for typ,key,mul in z['terms']:
 assert typ in ('i','e') and (typ,key)not in seen;seen.add((typ,key));a=F(mul);assert a and (typ=='e'or a>0)
 if key=='Jtarget':assert typ=='e';v=J-25*o
 elif key=='zeroatom1151':assert typ=='e';v=r['atom1151']
 elif key=='equF1':assert typ=='i';v=o-e['old']['Fa']
 elif key=='nativeEP':assert typ=='i';v=S-E
 elif key.startswith('tg/'):
  b=int(key.split('/')[1]);assert typ=='i';v=U-(2*b+1)*N+b*(b+1)*o
 elif key.startswith('scheme/'):
  _,i,d,m=key.split('/');assert typ=='i' and 28<=int(d)<=30;v=put(int(i),int(m),int(d))
 else:v=(r if typ=='i'else k)[key]
 tot+=a*v
assert len(seen)==159 and len(tot)==221 and tot==-r['cspu']
assert floor(-lo/6)==266
print('PASS original 221 negative-cspu price',len(seen),'terms, upper',-lo,'H0 <=',floor(-lo/6))
def ed(i,j,mode):
 if i//4!=j//4:return mode==1 and i%4==j%4
 return (i-j)%4 in (1,3) if mode==0 else True
for mode in (0,1):
 pairs=0
 for U in combinations(range(8),4):
  V=tuple(i for i in range(8) if i not in U)
  if U>V:continue
  def graph(Q):
   E=[(i,j)for i,j in combinations(Q,2)if ed(i,j,mode)]
   if len(E)!=2 or len(set(E[0]+E[1]))!=4:return
   return E
  x,y=graph(U),graph(V)
  if not x or not y:continue
  # Each receipt splits one edge from either component; equal-difference
  # relation follows from equality of the two four-label component sums.
  assert all(i//4==j//4 for i,j in x+y)
  pairs+=1
 assert pairs==(8,3)[mode];print('PASS collision-pair multiplicity',pairs)
q=ceil(F(99*comb(5,2)+5*(550-5*99)-comb(25,2),7));assert q==138
assert 59-3*(266-q)//8==11
print('PASS physical K4,4 eight-words >= 11')

