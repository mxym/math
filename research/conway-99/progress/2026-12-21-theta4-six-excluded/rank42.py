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

from collections import Counter
d=Counter()
for z in combinations(words,6):
 d[rank([[12 if i==j else 6-2*(i^j).bit_count()for j in z]for i in z])]+=1
assert sum(d.values())==8008 and min(d)==3;print('rank histogram',sorted(d.items()))

