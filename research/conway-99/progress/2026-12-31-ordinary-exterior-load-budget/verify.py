from itertools import combinations
from collections import Counter
C=lambda v:v*(v-1)//2
ps=[]
for b3 in range(2):
 for b2 in range(6):
  b1=10-3*b3-2*b2;b0=11-b1-b2-b3
  if min(b0,b1)<0:continue
  W=3*b3+b2
  for t in range(4):
   d2=9-W-3*t;d1=48-3*t-2*d2;d0=64-d1-d2-t
   if min(d0,d1,d2)<0:continue
   if t and b0<3 or t>=2 and b0<4:continue
   assert 16+sum(n*C(v+2)for v,n in enumerate((b0,b1,b2,b3)))+d2+3*t==56
   assert W<=6 and t+b3<=2
   if t>=2:assert (t,d2,b0,b1,b2,b3)==(2,0,4,4,3,0)
   ps.append((t,b3,W))
assert ps and max(t+b for t,b,w in ps)==2 and max(w for t,b,w in ps)==6
E=list(combinations(range(7),2));can=Counter()
for edges in combinations(E,5):
 nb=[set()for _ in range(7)]
 for a,b in edges:nb[a].add(b);nb[b].add(a)
 if sorted(map(len,nb))!=[1,1,1,1,2,2,2]:continue
 todo=set(range(7));comp=[]
 while todo:
  cur={todo.pop()};new=cur.copy()
  while new:
   new=set.union(*(nb[v]for v in new))&todo;cur|=new;todo-=new
  comp.append((len(cur),sum(len(nb[v])for v in cur)//2))
 can[tuple(sorted(comp))]+=1
assert set(can)=={((2,1),(5,4)),((3,2),(4,3)),((2,1),(2,1),(3,3))}
print('PASS: profiles',len(ps),'blind wedges <=6; at most 2 load-three; two-Y equality graph shapes',sorted(can.items()))
