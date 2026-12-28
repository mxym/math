from collections import Counter
from itertools import combinations
C=(53,77,83,106,154,166,169,212)
adj=[{j+8 for j in range(8) if r>>j&1} for r in C]
adj.extend([{i for i,r in enumerate(C) if r>>j&1}for j in range(8)])
sq=[frozenset((a,b))|(adj[a]&adj[b]) for a,b in combinations(range(8),2) if len(adj[a]&adj[b])==2]
assert len(sq)==20
blind=Counter(); rings=Counter()
for s in sq:
 b=[i for i in range(16) if i not in s and not adj[i]&s]
 assert len(b)==4 and len(set(range(8))&set(b))==2
 assert all(len(adj[i]-s)==2 for i in s)
 blind[tuple(sorted(len(adj[i]&set(b)) for i in b))]+=1
assert blind=={(1,1,1,1):12,(1,1,2,2):8}
for n in (4,5):
 e=list(combinations(range(n),2))
 for m in range(1<<len(e)):
  h=m.bit_count()
  norm=140-40*n+8*len(e)-4*h
  if norm<0 or 0<norm<14:continue
  deg=[sum((m>>k)&1 for k,ij in enumerate(e) if i in ij) for i in range(n)]
  # W=0 iff all its coordinates, including the square, vanish;
  # and in that event 28=f_i.(sum f_j)=16+4(s-1)-2deg(i).
  if norm==0 and (n!=5 or any(28!=16+4*(n-1)-2*d for d in deg)):continue
  if n==4 and h==3:continue # W is a fifth new full 016
  if n==5 and h==1:continue # W is ordinary 016, meets a parent in nonsquare blind four-set
  rings[n,h]+=1
assert rings=={(4,0):1,(4,1):6,(4,2):15,(5,0):1,(5,5):12}
print('PASS C8 square-blind induced degree patterns',dict(blind))
print('PASS labeled angular families',dict(rings))

