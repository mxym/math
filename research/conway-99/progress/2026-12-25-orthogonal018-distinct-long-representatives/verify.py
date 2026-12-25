from itertools import combinations, product
def cycle_signs():
 for p,q in product((-1,1),repeat=2):
  ds=[p,q,p,q]
  sol=[s for s in product((-1,1),repeat=4) if all(s[i]*s[(i+1)%4]==ds[i] for i in range(4))]
  assert len(sol)==2 and all(all(abs(36*s[i]+s[(i+1)%4]*4*ds[i])==40 for i in range(4)) for s in sol)
 for es,rects in [(list(combinations(range(4),2)),[(0,1,2,3),(0,1,3,2),(0,2,1,3)]), ([(i,j)for i in (0,1) for j in (2,3,4)],[(0,i,1,j)for i,j in combinations((2,3,4),2)])]:
  for lab in product((-1,1), repeat=len(es)):
   labels=dict(zip(es,lab))
   def val(path):
    p=1
    for i in range(4):p*=labels[tuple(sorted((path[i],path[(i+1)%4])))]
    return p
   signs=[val(z)for z in rects]
   assert 1 in signs and signs[0]*signs[1]*signs[2]==1
def reduced_graphs():
 keep={}
 for k in range(4):
  n=4+k;ch=list(range(4,n));ce=list(combinations(ch,2))
  for mask in range(1<<len(ce)):
   Edges=[(0,i)for i in (1,2,3)]+[(i-3,i)for i in ch]+[ij for j,ij in enumerate(ce)if mask>>j&1]
   adj=[set()for _ in range(n)]
   for i,j in Edges:adj[i].add(j);adj[j].add(i)
   if any(len(adj[i]&adj[j])>(0 if j in adj[i] else 1)for i,j in combinations(range(n),2)):continue
   if any(all(j not in adj[i]for i,j in combinations(U,2))for U in combinations(range(n),4)):continue
   if any(len(set(range(n))-{i,j}-adj[i]-adj[j])>=3 for i,j in combinations(range(n),2)):continue
   assert n<7 and len(Edges)<=n
   keep[n]=max(keep.get(n,0),len(Edges))
 assert keep=={4:3,5:4,6:6}
 print('degree-three census: maximal edges per connected class',keep)
cycle_signs();reduced_graphs();print('PASS signed rectangle obstruction and norm-36 parity pseudoforest')
