from gen import *
from anchor import model
from sidegen import side
from itertools import permutations
import json
def sym(A):
 # preserving Y1,Y2 orientation, and W positive two-set
 am=[sum(1<<i for i in range(len(A)) if j>>i&1)for j in A]
 for xp in permutations(range(4)):
  if any((xp[i]^1)!=xp[i^1] for i in range(4)):continue
  for p in permutations(range(4,7)):
   for q in permutations(range(7,10)):
    for c in permutations(range(10,12)):
     g=xp+p+q+c
     if all(sum(1<<g[u]for u in ids(A[k]))==A[g[k]] for k in range(12)):
      yield g
def sbasis(a,p,q,r,md):
 gt=list(sym(graph(a,p,q,r)));bc=set(side(a,p,q,r,md,0));total=len(bc)
 # Reorder masks by root then by full integer (side() already has this order).
 def normal(s):return tuple(sorted(s,key=lambda m:((m&15),m)))
 for key in sorted(bc):
  if key not in bc:continue
  orb={normal([perm(m,g)for m in key])for g in gt};assert key==min(orb)and orb.issubset(bc)
  bc-=orb;yield key,len(orb)
 assert not bc
if __name__=='__main__':
 with open('one-boards.txt','w') as z:
  for r in range(3):
   oo=reps(r)
   for j,u,v in map(json.loads,open('result-%d.jsonl'%r)):
    if u!='open':continue
    (a,p,q),mult=oo[j];md=model(a,p,q,r,2);ss=list(sbasis(a,p,q,r,md))
    print(r,j,len(ss),sum(b for t,b in ss),flush=True)
    for masks,mul in ss:print(r,j,a,p,q,mul,*masks,file=z)
