from pathlib import Path
from base import get,it
import sys
from collections import defaultdict
b=int(sys.argv[1]);mode=int(sys.argv[2]);meta,Y,N,F=get(b)
Y,N=[list(map(int,l.split()))for l in Path(f'prop{b:02}').read_text().splitlines()]
F=[f+[0]*40 for f in F];ids=([0,1,2,3],[4,5,6,7],[0,2,4,6],[0,1,2,3,8],[0,1,2,3,8,9],list(range(10)),list(range(16)))[mode]
color={};groups=[]
for i in range(99):
 key=tuple((F[k][i]if k<10 else 3*([0,1,2,3,8,9][k-10]==i)-int(bool(Y[[0,1,2,3,8,9][k-10]]>>i&1)))for k in ids)
 if key not in color:color[key]=len(groups);groups.append([])
 groups[color[key]].append(i)
# Need all-zero group last. Sort positive-heavy classes first for speed, then last external group
groups.sort(key=lambda g:(sum(abs(F[k][g[0]]) for k in ids if k<10),-len(g)),reverse=True);assert 98 in groups[-1]
gcolor=[next(j for j,q in enumerate(groups)if i in q)for i in range(99)]
# Every available genuine or complete-root field constant on these classes is available, inc station d_0...d_9 with q1 but no unit assumption
roots=[0,1,2,3,8,9];fs=F+[[3*(r==i)-int(bool(Y[r]>>i&1))for i in range(99)]for r in roots]
use=[k for k,z in enumerate(fs)if all(not any(z[i]!=z[g[0]] for i in g)for g in groups)]
with open('sinput','w')as h:
 print(len(groups),len(use),file=h);print(*(len(g)for g in groups),file=h)
 for k in use:print(int(k not in (8,9)),(k if k<8 else 10 if k<10 else 11),*(fs[k][q[0]]for q in groups),file=h)
 for i in range(60):
  y=Y[i] if i<59 else 0;n=(N[i]if i<59 else (1<<i))
  if i>=59:
   for r in roots:n|=1<<r
  l=[sum(y>>j&1 for j in q)for q in groups];u=[len(q)-sum(n>>j&1 for j in q)for q in groups];print(i,1 if i<59 else 40,gcolor[i],*l,*u,file=h)
print(len(groups),len(use),flush=True)
