from sym import *
from pathlib import Path
lines=Path('single-21.txt').read_text().splitlines()
for l in lines:
 a=list(map(int,l.split()));idx,mode=a[:2];P=a[2:5];L=a[6:14];dest=a[14:];maps=[];best=None
 for gx,gh in hperms():
  if mode==2 and {gh[2],gh[4]}!={2,4}:continue
  # own matching caps automatically invariant in mode1.
  P0=[perm(v,gh)for v in P];P1=sorted(P0);gp=[P1.index(v)for v in P0]
  kv=[(gx[i//2],perm(L[i],gp),gh[dest[i]] if dest[i]>=0 else -1)for i in range(8)]
  key=(tuple(P1),tuple(sorted(kv)))
  if best is not None and key>best:continue
  if best!=key:best=key;maps=[]
  choices=[]
  for x in range(4):
   ii=sorted([i for i in range(8)if gx[i//2]==x],key=lambda i:kv[i]);choices.append([ii,ii[::-1]]if kv[ii[0]]==kv[ii[1]]else[ii])
  for a0 in product(*choices):
   ls=sum((list(z)for z in a0),[]);gl=[ls.index(i)for i in range(8)]
   maps.append([*gx,*(4+h for h in gh),*(14+p for p in gp),*(20+j for j in gl)])
 print(idx,len(maps),*(w for z in maps for w in z))
