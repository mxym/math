from itertools import combinations,product
from functools import lru_cache
from collections import Counter
E=[x for x in range(32)if x.bit_count()%2==0]; O=[x for x in range(32)if x.bit_count()%2]
def rank7(G):
 A=[[t%7 for t in r]for r in G];h=0
 for j in range(len(A)):
  k=next((i for i in range(h,len(A))if A[i][j]),None)
  if k is None:continue
  A[h],A[k]=A[k],A[h];iv=pow(A[h][j],-1,7)
  for i in range(h+1,len(A)):
   v=iv*A[i][j]%7
   for l in range(j,len(A)):A[i][l]=(A[i][l]-v*A[h][l])%7
  h+=1
 return h
@lru_cache(None)
def rank(A):
 return rank7([[12 if i==j else 6-2*(i^j).bit_count()for j in A]for i in A])
def signed(x):return tuple(1-2*(x>>i&1)for i in range(6))
C=Counter()
for a in range(4,9):
 for L in combinations(E,a):
  T0=[w for w in O if all((w^x).bit_count()==3 for x in L)]
  for T in combinations(T0,8-a):
   r=rank(L)+rank(T)
   if r>4:continue
   W=[signed(x)for x in L+T]
   if any(abs(sum(x[i]*x[j] for x in W))>7 for i,j in combinations(range(6),2)):continue
   four=any(all(sum(s*w[i]for s,w in zip(sign,rows))==0 for i in range(6))for rows in combinations(W[:a],4)for sign in product((-1,1),repeat=4))
   C[a,r,four]+=1
assert C=={(6,4,True):120,(4,2,True):60}
print(C)
