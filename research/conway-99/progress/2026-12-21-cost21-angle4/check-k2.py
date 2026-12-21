from itertools import combinations
from collections import Counter
Mlist=[[53,77,83,106,154,166,169,212],[85,90,102,105,141,147,170,180],[58,86,89,101,149,163,172,202],[86,89,101,106,149,154,163,172],[85,90,102,105,150,153,165,170]]
def ids(a):return [i for i in range(16)if a>>i&1]
def mask(A):return sum(1<<i for i in A)
eidx=[(0,0),(24,0),(16,0),(42,8),(72,0)];done=[]
for M in Mlist:
 adj=[0]*16
 for j,w in enumerate(M):
  adj[8+j]=w
  for i in range(8):
   if w>>i&1:adj[i]|=1<<(8+j)
 p=[mask(x) for x in combinations(range(8),2) if (adj[x[0]]&adj[x[1]]).bit_count()<2]
 n=[mask(x) for x in combinations(range(8,16),2)if (adj[x[0]]&adj[x[1]]).bit_count()<2]
 words=[x|y for x in p for y in n if all((adj[i]&(x|y)).bit_count()==1 for i in ids(x|y))]
 cnt=Counter();witness=[]
 for A,B in combinations(words,2):
  if A&B or not all((adj[i]&B).bit_count()==1 for i in ids(A)) or not all((adj[i]&A).bit_count()==1 for i in ids(B)):continue
  W=A|B;F=65535^W
  cnt['wing']+=1
  for R_ in combinations(ids(F),4):
   R=mask(R_);S=F^R
   if R>S or any(sorted((adj[i]&H).bit_count() for i in ids(H))!=[1,1,2,2] for H in (R,S)):continue
   if any((adj[i]&R).bit_count()!=1 for i in ids(W)):continue
   cnt['split']+=1;witness.append((A,B,R,S))
 print(len(words),cnt)
 u,v=eidx[len(done)]
 assert (cnt['wing'],cnt['split'])==(u,v);done.append((u,v))
