import profiles as p
from itertools import product
cs=range(4);frames=set()
import sys
indexes=set(map(int,sys.stdin.read().split()))
for ix, (t,C,fi,y) in enumerate(p.enum()):
 if ix not in indexes:continue
 for a,d in product(cs,(-1,1)):
  rot=lambda i:(a+d*i)%4
  ma=lambda m:sum(1<<rot(i)for i in cs if m>>i&1)
  hh=[()]*4;ff={ma(m):v for m,v in zip(p.P,fi)}
  for i in cs:hh[rot(i)]=tuple(sorted(ma(m) for m in C[i][1]))
  A=lambda c:(sum(hh[i].count(0)for i in [c,c+2]),len(hh[c])+len(hh[c+2]))
  if A(0)<A(1):continue
  frames.add((tuple(hh),tuple(ff[m] for m in p.P)))
for hh,ff in sorted(frames):
 print(*[len(q)*256+sum(x<<(4*j)for j,x in enumerate(q))for q in hh],*ff)
