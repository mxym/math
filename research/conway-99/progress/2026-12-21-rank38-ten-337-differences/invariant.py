#!/usr/bin/env python3
from itertools import product
from collections import Counter
v=(1,2,0,0,0,0)
u=(0,4,0,0,1,3)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
V=[x for x in product(range(7),repeat=6) if dot(x,x)==5]
assert len(V)==16856 and dot(v,v)==dot(u,u)==5 and dot(v,u)==1
V=[x for x in V if dot(x,v)==1 and dot(x,u) in (1,6)]
assert len(V)==651
A=[sum(1<<j for j,y in enumerate(V) if dot(x,y) in (1,6)) for x in V]
assert Counter(a.bit_count() for a in A)=={182:350,196:300,0:1}
order=sorted(range(len(A)),key=lambda i:(A[i].bit_count(),i))
A=[sum(((A[i]>>j)&1)<<q for q,j in enumerate(order)) for i in order]
N=[sum(1<<j for j in range(len(V)) if dot(V[i],V[j])==6) for i in order]
N=[sum(((a>>j)&1)<<q for q,j in enumerate(order)) for a in N]
uN=sum(1<<i for i,j in enumerate(order) if dot(u,V[j])==6)
hist=Counter();nodes=0
def check(path,pm):
 adj=[(uN&pm)]+[(N[i]&pm) | (((uN>>i)&1)<<len(V)) for i in path]
 ids=[len(V)]+path
 d=tuple(sorted(x.bit_count() for x in adj))
 val=0
 for k,i in enumerate(ids):
  for l in range(k+1,9):
   x=(adj[k]^adj[l]).bit_count()
   val+=10-x if (adj[k]>>ids[l])&1 else x
 total=val+sum(d)
 assert total==180
 hist[d]+=1
def expand(path,pm,P):
 global nodes
 nodes+=1
 if len(path)==8:check(path,pm);return
 Q=[];C=[];Z=P;k=0
 while Z:
  R=Z;k+=1
  while R:
   bit=R&-R;i=bit.bit_length()-1
   Q.append(i);C.append(k)
   Z^=bit
   R&=~(bit|A[i])
 for i,k in zip(reversed(Q),reversed(C)):
  if len(path)+k<8:return
  expand(path+[i],pm|(1<<i),P&A[i])
  P^=1<<i
expand([],0,(1<<len(A))-1)
assert nodes==2477820
assert hist=={(3,3,3,3,3,3,4,4,4):176400,(3,3,3,3,4,6,6,6,6):264600}
print(nodes,hist)
