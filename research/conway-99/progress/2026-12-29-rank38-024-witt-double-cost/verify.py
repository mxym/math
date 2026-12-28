from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from itertools import permutations
from math import prod
import runpy
P=Path(__file__).resolve().parent;core=runpy.run_path(str(P/'finite.py'))
def det(G):
 r=len(G)
 return sum((-1)**sum(i<j and p[i]>p[j]for i in range(r)for j in range(r))*prod(G[i][p[i]]for i in range(r))for p in permutations(range(r)))%7
forms=[tuple(map(int,l.split()))for l in (P/'forms.txt').read_text().splitlines()]
assert len(forms)==len(set(forms))==103 and all(len(f)==8 and f[0]>0 and min(f)>=0 for f in forms)
with TemporaryDirectory()as d:
 inp=Path(d)/'in';exe=Path(d)/'weights'
 with inp.open('w')as out:
  print(len(forms),file=out);[print(*f,file=out)for f in forms]; C={}
  for r in range(1,6):
   for G,B in core['supports'](r):
    g=det(G);assert g
    if r==5 and g not in (1,2,4):continue
    rad=int(r<3 or (r==3 and -g%7 in (1,2,4)))
    _,sets,V,U=core['compute'](G,B,0)
    for M in sets:
     ix=[i for i in range(len(V)) if M>>i&1]
     assert ix[:r]==list(range(r)) and len(ix)<=13
     A=[(sum(x*y for x,y in zip(V[i],U[j]))+3)%7-3 for i in ix for j in ix]
     print(r,len(ix),rad,*A,file=out);C[r,rad]=C.get((r,rad),0)+1
  assert C=={(1,1):1,(2,1):1,(3,1):5,(3,0):1,(4,0):45,(5,0):2008};print('PASS rank, possible radical, maximal sets:',C,flush=True)
 run(['c++','-std=c++17','-O2',str(P/'weights.cpp'),'-o',str(exe)],check=True)
 with inp.open('rb')as f:run([exe],stdin=f,check=True)
