from fractions import Fraction
from pathlib import Path
from math import lcm
from itertools import combinations
from collections import Counter
import json,sys
from profiles import build,restrict,shapes
H=[5*i for i in range(4)];L=[4*i+(i+1)%4 for i in range(4)]
E1=set(tuple(sorted((H[i],H[(i+1)%4]))) for i in range(4))
for i in range(4):
 for j in range(4):
  if j not in (i,(i+1)%4):E1.add(tuple(sorted((L[i],H[j]))))
E0=set()
for i in range(3):
 for j in range(3):
  if i!=j:
   for u in (4*i+3,12+i):E0.add(tuple(sorted((u,H[j]))))
assert len(shapes)==2
assert {tuple(e)for e in shapes[0][1]}==E1
assert {tuple(e)for e in shapes[1][1]}==E0
T=tuple(map(int,sys.argv[1:])) or (0,1)
for n in T:
 for e in (0,1):
  f=Path(__file__).with_name(f'w12-special-conditioned-{n}-{e}.json')
  mode,a,y=json.loads(f.read_text());assert mode==0 and a
  name,k,b,c=restrict(build(n,e,a),mode)
  V=dict(zip(k,b));assert sum(v for q,v in V.items()if q[0]=='WVpairs')==3840
  assert sum(v for q,v in V.items()if q[0]in ('VVpairs','VVsame'))==7080
  Y={tuple(r):Fraction(v)for r,v in y};assert len(Y)==len(y) and set(Y)<=set(k)
  D=lcm(*(a.denominator for a in Y.values()));U=[int(Y.get(x,0)*D)for x in k]
  assert sum(a*v for a,v in zip(U,b))<0
  assert all(sum(U[i]*v for i,v in z)>=0 for z in c)
  print('PASS',n,e,name,len(k),len(c),len(Y),flush=True)
