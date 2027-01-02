from itertools import permutations,combinations,product
from collections import Counter,defaultdict
from pathlib import Path
import sys
P=Path.cwd()
F,D=[list(map(int,s.split())) for s in (P/'perp4.in').read_text().splitlines()[:2]]
def profile(t):
 pins={-1-v:i for i,v in enumerate(t) if v<0}
 r=[v if v>=0 else D[-1-v] for v in t]
 row=[]
 for j in range(16):
  if j in pins:
   row.append((pins[j],255, int(j>=8)))
   continue
  adj=[i for i in range(14)if r[i]>>j&1]
  assert len(adj) in (0,2)
  ij=adj if adj else (254,254)
  row.append((*ij,int(j>=8)))
 return tuple(sorted(row))
def sv(t):return tuple(map(int,t.split()))
A={};B={}
for s in (P/'whole-ft.raw').read_text().splitlines():
 k,x,y,hp,hm,w,*ft=sv(s);t=tuple([-1-x,-1-y]+ft)
 if t not in A:A[t]=profile(t)
for s in (P/'perp4.surv').read_text().splitlines():
 if s.startswith('BOARD'):
  t=sv(' '.join(s.split()[4:]));B[t]=profile(t)
print('base',len(A),len(set(A.values())),len(B),len(set(B.values())),flush=True)
autos=[]
for g in permutations(range(7)):
 if g[0]:continue
 ns=[sum(1<<g[i] for i in range(7) if F[y]>>i&1)for y in range(7,14)]
 if set(ns)!=set(F[7:]):continue
 gg=tuple(g)+tuple(F.index(a)for a in ns);autos.append(gg)
def inj(p,mode):
 sets=set()
 for u in set(p.values()):
  for g in autos:
   u0=tuple(sorted((g[x] if x<14 else x,g[y] if y<14 else y,sg) for x,y,sg in u))
   assert (0,255,0)in u0
   sets.add(u0)
 return sorted(sets)
assert (len(A),len(set(A.values())),len(B),len(set(B.values())))==(5252,1427,235,117)
ready=inj(A,0)+inj(B,1);assert len(ready)==28824;print('sizes',len(ready),flush=True)
if __name__=='__main__':
 with open('panels.txt','w') as o:
  for z in ready:
   pin=sorted((x,sg)for x,y,sg in z if y==255)
   cells=[0]*100
   for x,y,sg in z:
    if y==255:continue
    cells[2*(7*x+y-7 if x<14 else 49)+sg]+=1
   print(len(pin),sum(1<<x for x,sg in pin if not sg),sum(1<<x for x,sg in pin if sg), *cells,file=o)
