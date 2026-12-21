from itertools import combinations
from collections import Counter
n=10
def t(i,j):
 if i<4 and j<4:return 4
 if i<4 or j<4:return 3
 return 4 if (i-4)//2==(j-4)//2 else 6
target=[0]+[t(0,i) for i in range(1,n)]
adj=[0]*n;sol=[];c=Counter()
def rec(i):
 if i==n:sol.append(tuple(adj));return
 need=target[i]-adj[i].bit_count()
 if need<0:return
 cand=[k for k in range(i+1,n)if adj[k].bit_count()<target[k]]
 for q in combinations(cand,need):
  added=sum(1<<k for k in q);adj[i]|=added
  for k in q:adj[k]|=1<<i
  ok=True
  for j in range(1,i):
   edge=((adj[j]>>i)&1);d=(adj[i]^adj[j]).bit_count();h=(10-d if edge else d)
   if h!=t(i,j):ok=False;break
  if ok:rec(i+1)
  adj[i]^=added
  for k in q:adj[k]^=1<<i
rec(1)
def spectrum(a):
 C=Counter()
 for S in range(1<<9):
  e=sum((a[i]^(S if not(S>>i&1)else ((1<<10)-1)^S)).bit_count()for i in range(10))//2
  C[e]+=1
 return tuple(sorted(C.items()))
for a in sol:c[spectrum(a)]+=1
expected={15:4,16:18,17:24,18:24,19:36,20:30,21:42,22:72,23:60,24:62,25:54,26:24,27:28,28:18,29:6,30:8,33:2}
assert len(sol)==24 and c=={tuple(sorted(expected.items())):24}
mint=120
for a in sol:
 for S in range(512):
  h=[a[i]^(S if not(S>>i&1)else ((1<<10)-1)^S)for i in range(10)]
  tr=sum((h[i]>>j & h[i]>>k & h[j]>>k)&1 for i,j,k in combinations(range(10),3))
  mint=min(mint,tr)
assert mint==2
print('PASS 24 normalized graphs, 512 physical switches each; 15..33 unit-040 lines and at least two equilateral distance-20 triangles.')

