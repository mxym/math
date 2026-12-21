from itertools import combinations,permutations
from collections import Counter
words=[w for w in range(32)if w.bit_count()%2==0]
def can(w):return w^63 if w&32 else w
def move(w,i):return can(w^((3<<i)if((w>>i)^(w>>(i+1)))&1 else 0))
gens=[[words.index(move(w,i))for w in words]for i in range(5)]+[[words.index(can(w^3))for w in words]]
def rank(M):
 A=[[x%7 for x in row]for row in M];k=0
 for j in range(len(A[0])):
  q=next((i for i in range(k,len(A))if A[i][j]),None)
  if q is None:continue
  A[q],A[k]=A[k],A[q];v=pow(A[k][j],-1,7)
  for i in range(k+1,len(A)):
   t=A[i][j]*v;A[i]=[(x-t*y)%7 for x,y in zip(A[i],A[k])]
  k+=1
 return k
def reps():
 pool={sum(1<<i for i in ids)for ids in combinations(range(16),7)};out={}
 while pool:
  start=min(pool);pool.remove(start);todo=[start];n=0
  while todo:
   m=todo.pop();n+=1;ids=[i for i in range(16)if m>>i&1]
   for g in gens:
    v=sum(1<<g[i]for i in ids)
    if v in pool:pool.remove(v);todo.append(v)
  c=tuple(w for i,w in enumerate(words)if start>>i&1)
  rk=rank([[12 if u==v else 6-2*(u^v).bit_count()for v in c]for u in c]);
  if rk>6:continue
  if any(abs(sum(1-2*(((w>>a)^(w>>b))&1) for w in c))>8 for a,b in combinations(range(6),2)):continue
  out[c]=(n,rk)
 return out
R=reps();assert R=={(0,3,5,6,9,10,12):(240,4),(0,3,5,6,9,10,17):(2880,6),(0,3,5,6,10,12,17):(2880,6),(3,5,6,9,10,12,17):(960,5)};print(R)

