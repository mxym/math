from itertools import combinations
Mlist=[[53,77,83,106,154,166,169,212],[85,90,102,105,141,147,170,180],[58,86,89,101,149,163,172,202],[86,89,101,106,149,154,163,172],[85,90,102,105,150,153,165,170]]
for M in Mlist:
 adj=[0]*16
 for j,bb in enumerate(M):
  adj[8+j]=bb
  for i in range(8):
   if bb>>i&1:adj[i]+=1<<(8+j)
 def cyc(mask):return all((adj[i]&mask).bit_count()==2 for i in range(16)if mask>>i&1)
 sq=[sum(1<<i for i in S) for S in combinations(range(16),4) if cyc(sum(1<<i for i in S))];he=[sum(1<<i for i in S) for S in combinations(range(16),6) if cyc(sum(1<<i for i in S))]
 hits=0
 for A in sq:
  for B in he:
   if A&B:continue
   C=65535^A^B
   if C<B or C not in he:continue
   if any((adj[i]&B).bit_count()!=1 for i in range(16)if (A>>i)&1):continue
   hits+=1
 print(len(sq),len(he),hits)
