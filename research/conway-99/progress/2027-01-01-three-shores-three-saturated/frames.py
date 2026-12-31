from itertools import permutations,combinations,product
from functools import cache
from pathlib import Path
import numpy as np
from orbits import E,P,T,A,B
def M(m):
 t=[-1]*7;t[m]=m
 def gen():
  i=next((i for i,v in enumerate(t) if v==-1),None)
  if i==None:yield tuple(t);return
  for j in range(i+1,7):
   if t[j]!=-1:continue
   t[i]=j;t[j]=i
   yield from gen()
   t[i]=t[j]=-1
 yield from gen()
MATS=sum((list(M(i)) for i in range(7)),[])
def norm(sh,m):
 best=None
 for ord in permutations(sh):
  for g in T:
   u=tuple(g[j] for j in ord[0]);i=tuple(u.index(x) for x in range(7));v=tuple(u[m[t]] for t in i)
   b=min(tuple(g[ord[1][k]] for k in i) for g in T);c=min(tuple(g[ord[2][k]] for k in i) for g in T)
   key=(b,c,v)
   if best is None or key<best:best=key
 return best
def load():
 out=[];seen=set()
 for l in Path('e3frames.txt').read_text().splitlines():
  b,c,m,*bl=map(int,l.split());sh=(tuple(range(7)),B[b],A[c]);mt=MATS[m];key=norm(sh,mt)
  if key not in seen:out.append((sh,mt,bl));seen.add(key)
 return out
def adj(frame):
 sh,mt,bl=frame;K=np.zeros((39,39),dtype=int)
 def edge(i,j):K[i,j]=K[j,i]=1
 for l,p in enumerate(sh):
  for x,y in E:edge(7*l+x,7*l+y)
  for i,j in enumerate(p):
   for v in P[j]:edge(21+i,7*l+v)
 for i,j in combinations((0,7,14),2):edge(i,j)
 for i,j in enumerate(mt):
  if i!=j:edge(21+i,21+j)
 for h,mask in enumerate(bl):
  for d in range(7):
   if mask>>d&1:edge(h+28,d+21)
 return K
if __name__=='__main__':
 print('Canonical survivors:',len(load()))
