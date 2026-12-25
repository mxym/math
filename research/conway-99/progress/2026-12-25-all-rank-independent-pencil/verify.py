"""Enumerate the four unlabelled bipolar minimum-deficit masks using rooted degree sections."""
from itertools import product,combinations,permutations
from collections import Counter,defaultdict
def typ(n,e):
 deg=[sum(x in uv for uv in e)for x in range(n)]
 D=[i for i,d in enumerate(deg)if d>2]
 if len(D)==1:
  z=D[0]; todo=set(range(n))-{z};sizes=[]
  while todo:
   seen={min(todo)}
   while True:
    b=seen|{a for x in seen for a in todo if tuple(sorted((x,a)))in e}
    if b==seen:break
    seen=b
   sizes.append(len(seen)+1);todo-=seen
  return ('joined-cycles',tuple(sorted(sizes)))
 assert len(D)==2
 a,b=D; L=[]
 for start in range(n):
  if tuple(sorted((a,start)))not in e:continue
  prev=a;x=start;k=1
  while x not in D:
   prev,x=x,next(i for i in range(n)if i!=prev and tuple(sorted((x,i)))in e);k+=1
  assert x==b;L.append(k)
 return('theta',tuple(sorted(L)))
counts=Counter()
# a,b are bipartition sizes; full labels outside have no bearing. Minimum degree two and m=n+1.
for n in (5,6,7):
 for a in range(2,n//2+1):
  b=n-a
  for ed in combinations(list(product(range(a),range(a,n))),n+1):
   e=set(ed)
   if any(sum(i in uv for uv in e)<2 for i in range(n)):continue
   # reject disconnected or a bridge (using unsigned bipartite conservation).
   for rem in e:
    seen={0}
    while True:
     t=seen|{x for uv in e-{rem} if seen.intersection(uv) for x in uv}
     if t==seen:break
     seen=t
    if len(seen)<n:break
   else:counts[n,typ(n,e)]+=1
assert set(counts)=={(5,('theta',(2,2,2))),(6,('theta',(1,3,3))),(7,('theta',(2,2,4))),(7,('joined-cycles',(4,4)))}
# same-sign disjoint edges in the two odd cycles sharing a centre
P=[(0,1),(0,2),(3,4)];N=[(1,2),(0,3),(0,4)]
for es in(P,N):assert all(any(not set(v)&set(w)for w in es)for v in es)
assert [(i,j)for i,j in combinations(range(1,5),2)if any(b*b*i==a*a*j for a in range(1,5)for b in range(1,5))]==[(1,4)]
print('PASS: pencil dimension at least two; minimum deficit masks by fixed bipartition:',dict(counts))
