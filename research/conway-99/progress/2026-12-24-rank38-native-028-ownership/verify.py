from itertools import combinations
from functools import lru_cache
def private(e):
 out=set()
 for own in range(1,16):
  P=[i for i in range(4) if own>>i&1];N=[i for i in range(4)if i not in P]
  ep=[(i,j)for i in P for j in N]
  for m in range(1<<len(ep)):
   edges=[x for j,x in enumerate(ep)if m>>j&1]
   l=len(edges);sig=len(P)-len(N)
   if min(70+14*(e-l)+7*s*sig for s in(-1,1))==14:continue
   ks=[4-sum(i in edge for edge in edges)for i in range(4)]
   out.add((sum(ks),sum(k*(k-1)//2 for k in ks)))
 return out
def add(S,k,lim):
 out={(0,0)}
 for _ in range(k):out={(a+x,b+y)for a,b in out for x,y in S if a+x<=lim and b+y<=98}
 return out
caps=[]
for e in range(6):
 kset=private(e); feasible=[]
 for n in range(10,16):
  P=add(kset,n,140-4*e);Z=add([(k,k*(k-1)//2)for k in range(6)],71-4*n,140-4*e-n*min(k for k,l in kset))
  for V in range(2*(e//2)+1):
   if any((140-4*e-a,98-9*e-V-b)in Z for a,b in P):
    feasible.append(n);break
 cap=max(feasible,default=9);caps.append(cap)
assert caps==[12,15,15,15,15,13],caps
print('PASS unit native 028: private-site split caps by single-shore internal edges',caps)
