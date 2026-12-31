from itertools import combinations as C, combinations_with_replacement as CR, permutations,product
from collections import Counter
from functools import cache
nodes=tuple(range(6)); pp=list(C(nodes,2))
bi=lambda x:1<<x
pc=int.bit_count
def mask(I):return sum(map(bi,I))
mask2=[mask(p) for p in pp];mask3=[mask(p) for p in C(nodes,3)]; mask4=[mask(p) for p in C(nodes,4)]
def groups(m):
 for sw in range(2):
  for a,b in product(permutations(range(3)),repeat=2):
   g=tuple(x+3*sw for x in a)+tuple(x+3*(1-sw) for x in b)
   if m and {g[0],g[3]}!={0,3}:continue
   yield [mask(g[j] for j in nodes if k>>j&1) for k in range(64)]
def heavy(typ):
 if typ==0:
  yield from CR(mask3,2)
 if typ==1:
  pairs=[p for p in CR(mask3,2) if pc(p[0]&p[1])<=1]
  for u,v in CR(pairs,2):yield u+v
 if typ==2:
  for mid in mask4:
   for x,y in CR(mask3,2):yield (mid,x,y)
@cache
def gs(m):return tuple(groups(m))
def canon(t,H):
 def rec(L):
  if t==0:return tuple(sorted(L))
  if t==1:return tuple(x for p in sorted([sorted(L[:2]),sorted(L[2:])]) for x in p)
  return (L[0],)+tuple(sorted(L[1:]))
 return min(rec([p[x] for x in H]) for p in gs(t!=0))
def charts(t):
 m=int(t!=0); F=[(0,3)] if m else []; # F core edges
 E= [[(0,1)],[(0,1),(2,3)],[(0,1),(0,2)]][t]
 for H in heavy(t):
  if H!=canon(t,H):continue
  bl=list(H)
  cc={p:sum(int(b&M==M) for b in H) for p,M in zip(pp,mask2)}
  if any(n>2-(p in F) for p,n in cc.items()):continue
  for i in range(3):
   for j in range(3,6):bl+= [bi(i)|bi(j)]*(2-((i,j) in F)-cc[i,j])
  rr=[6+int(m and i in (0,3))-sum(b>>i&1 for b in bl) for i in nodes]
  good=True
  for base in (0,3):
   for i,j in C(range(base,base+3),2):
    z=rr[i]+rr[j]-rr[3*base+3-i-j]
    if z%2 or z<0 or z//2+cc[i,j]>2:good=False;break
    bl += [bi(i)|bi(j)]*(z//2)
   if not good:break
  if not good:continue
  assert len(bl)==17
  adj=[0]*23
  def edge(a,b):adj[a]|=1<<b;adj[b]|=1<<a
  for i,j in F:edge(i,j)
  for i,j in E:edge(6+i,6+j)
  for s,b in enumerate(bl):
   for i in nodes:
    if b>>i&1:edge(i,s+6)
  if any(pc(adj[i]&adj[j])>2-(adj[i]>>j&1) for i,j in C(range(23),2)):continue
  yield t,H,bl,adj
def allcharts():
 for t in range(3):yield from charts(t)
if __name__=='__main__':
 print(Counter(c[0] for c in allcharts()))
