from pathlib import Path
import sys,runpy,json
from fractions import Fraction as F
from math import ceil
from itertools import combinations
from collections import Counter
P=Path(__file__).resolve().parent
old=Path(sys.argv[1])if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(old)]+sys.argv[2:];st=runpy.run_path(str(old))
S,E,N,U,J,o,r,k,put=[st[t]for t in ('S','E','N','U','J','o','r','k','put')]
from math import gcd
en=st['env'];C=en['C'];w3=(2,-2,0,1,1,0,-2,50,50);h3=[sum(row[l]*w3[j]*w3[l]for j,row in enumerate(t)for l in range(9))for t in C];div=gcd(*h3);h3=[x//div for x in h3];assert h3[7]>0 and h3==[h3[j]for j in (0,6,5,4,3,2,1,8,7)]
en['K'][3]=h3,1
for file,goal,t,n in [('minusS',-S,-15,158),('minusJ',-J,-33,164)]:
 z=json.loads((P/(file+'.json')).read_text());assert z['goal']==('minusS0'if file=='minusS'else file)and z['allow']=='kw';v=F(z['floor'])*o;seen=set()
 for typ,key,m in z['terms']:
  a=F(m);assert a and (typ=='e'or(typ=='i'and a>0))and (typ,key)not in seen;seen.add((typ,key))
  if key=='nativeEP':assert typ=='i';y=S-E
  elif key.startswith('scheme/'):
   _,i,d,h=key.split('/');assert typ=='i'and d=='30';y=put(int(i),int(h),int(d))
  elif key.startswith('tg/'):
   assert typ=='i';b=int(key.split('/')[1]);y=U-(2*b+1)*N+b*(b+1)*o
  else:y=(k if typ=='e'else r)[key]
  v+=a*y
 assert v==goal and ceil(F(z['floor']))==t and len(seen)==n
 print(file,len(seen),z['floor'],flush=True)
for n in (5,9):
 M=[[22 if i==j else 1 if max(i,j)<n and(i-j)%n in (1,n-1)else 8 for j in range(11)]for i in range(11)];V=[]
 for s in combinations(range(11),6):
  a=[1 if i in s else -1 for i in range(11)];dv=[sum(x*y for x,y in zip(row,a))for row in M];assert all(x%2==0 for x in dv);v=tuple(x//2 for x in dv)
  if sum(x*y for x,y in zip(a,v))!=46:continue
  assert 11 in v;V.append((a,v))
 assert len(V)==len({v for a,v in V})==(7 if n==5 else 36)
 edges=0
 for (a,v),(b,w) in combinations(V,2):
  t=sum(x*y for x,y in zip(a,w));assert t%2==0 and t//2 in (-12,-5,2,9);edges+=t==-24
 assert edges==(6 if n==5 else 54)
 print('cycle',n,'distinct nonstation fields',len(V),'negative-12 edges',edges)
print('PASS kw S<=15, 17<=J<=33, eleven-word C9 excluded on kw, C5 forces 7 actual native 123s on every rank-38 palette.')
