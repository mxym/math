import json,itertools,sys,numpy as np
from pathlib import Path
from collections import Counter
def core(tw,rr,ss):
 m=np.zeros((28,28),dtype=np.int64)
 for i in range(16):m[i,i^1]=1
 for i in range(8):
  k=i//2;s=i%2
  for j in [8+i,8+2*((k+1)%4)+(s^int(tw and k==3))]:m[i,j]=m[j,i]=1
 for j,v in enumerate(rr):
  for i in range(8):
   if v>>i&1:m[i,22+j]=m[22+j,i]=1
 for j,v in enumerate(ss):
  for i in range(8):
   if v>>i&1:m[8+i,16+j]=m[16+j,8+i]=1
 return m
def universe(tw):
 src=[[int(x)for x in row.split()]for row in open('decks4'+str(tw))];deckmap={tuple(v[1:]):i for i,v in enumerate(src)}
 adj=core(tw,[0]*6,[0]*6)[:16,:16]
 bkeys={tuple(np.flatnonzero(adj[:8,j])):j for j in range(8,16)};au=[]
 for perm in itertools.permutations(range(4)):
  for flips in itertools.product((0,1),repeat=4):
   p={i:2*perm[i//2]+((i%2)^flips[i//2])for i in range(8)}
   new={bkeys[k]:bkeys.get(tuple(sorted(p[i]for i in k)))for k in bkeys}
   if None in new.values() or any(new[i^1]!=(new[i]^1)for i in new):continue
   au.append(p|new)
 assert len(au)==16
 trans=[]
 for pm in au:
  obs=[]
  for lead in [0,8]:
   t={j:pm[lead+j]-lead for j in range(8)}
   s2=lambda a:sum(1<<t[i]for i in range(8)if a>>i&1)
   obs.append([deckmap[tuple(sorted(s2(v)for v in row[1:]))]for row in src])
  trans.append(obs)
 orig={(i,j)for i,u in enumerate(src) if u[0]==4 for j,v in enumerate(src)}
 reps={min((p[i],q[j])for p,q in trans)for i,j in orig}
 return src,reps,trans
