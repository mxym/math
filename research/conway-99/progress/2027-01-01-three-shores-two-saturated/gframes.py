from frames import *
from collections import defaultdict
I=tuple(range(7));pairs=tuple(combinations(I,2))
def apply(m,p):
 return sum(1<<pairs.index(tuple(sorted((p[i],p[j])))) for k,(i,j) in enumerate(pairs) if m>>k&1)
@cache
def canons(b,c):
 sh=(I,B[b],A[c]);best=None;maps=[]
 for ord in permutations(sh):
  for g in T:
   u=tuple(g[j] for j in ord[0]);i=tuple(u.index(x) for x in I)
   e1=min(tuple(h[ord[1][k]] for k in i) for h in T);e2=min(tuple(h[ord[2][k]] for k in i) for h in T)
   key=(e1,e2)
   if best is None or key<best:best=key;maps=[u]
   elif key==best:maps.append(u)
 return best,maps
def canon(e):
 out=[];seen=set()
 for line in Path(f'g{e}.rows').read_text().splitlines():
  b,c,m=map(int,line.split());u,v=canons(b,c);k=(u,min(apply(m,t) for t in v))
  if k not in seen:out.append((b,c,m));seen.add(k)
 return out
def graph(f):
 b,c,m=f;sh=(I,B[b],A[c]);K=np.zeros((28,28),dtype=int)
 def add(x,y):K[x,y]=K[y,x]=1
 for h,s in enumerate(sh):
  for i,j in E:add(i+7*h,j+7*h)
  for i,z in enumerate(s):
   for j in P[z]:add(21+i,7*h+j)
 for i,j in combinations([0,7,14],2):add(i,j)
 for k,(i,j) in enumerate(pairs):
  if m>>k&1:add(i+21,j+21)
 return K
if __name__=='__main__':
 for e in [2,1,0]:
  a=canon(e);print('edges/canonical',e,len(a),flush=True);Path(f'canon{e}.txt').write_text(''.join(' '.join(map(str,v))+'\n' for v in a))

