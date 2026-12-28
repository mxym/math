from itertools import combinations,combinations_with_replacement,product,permutations
from collections import Counter
def ids(m):
 while m:x=m&-m;yield x.bit_length()-1;m-=x
def perm(m,t):return sum(1<<t[i] for i in ids(m))

E0=(3,12,5,5,10,10,9,9,6,6)
Xperm=[g for g in permutations(range(4))if all(g[i^1]==(g[i]^1)for i in range(4))]
def hperms():
 for g in Xperm:
  y=[perm(m,g)for m in E0]
  for bits in range(16):
   z=[None]*10
   for k in range(10):
    tg=y[k];idx=E0.index(tg);z[k]=idx+(((k%2)^(bits>>(idx//2-1)&1))if k>=2 else 0)
   assert len(set(z))==10;yield(tuple(g),tuple(z))
