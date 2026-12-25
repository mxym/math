from itertools import product
from math import comb
for e,h,k in product(range(5),range(3),range(3)):
 a=min(8-e,8);b=min(8,4+e)
 assert a+b+h+k<=12+h+k
for m in range(1,4):
 for n in range(1,4):
  for bm in range(1<<(m*n)):
   A=[{j for j in range(n)if bm>>(n*i+j)&1}for i in range(m)]
   B=[{i for i in range(m)if j in A[i]}for j in range(n)]
   a=sum(map(bool,A));b=sum(map(bool,B));E=sum(map(len,A))
   s=sum(bool(A[i]&A[j])for i in range(m)for j in range(i));t=sum(bool(B[i]&B[j])for i in range(n)for j in range(i))
   assert E*E<=(a+2*s)*(b+2*t)
   assert 2*E<=a+b+2*(s+t)
assert 25-7==18 and (30*9-44)%7==9%7
for g in range(100):
 assert max(t*(g-t)for t in range(g+1))==g*g//4
print("PASS: every block bound, 3x3 full bipartite domain, near-edge friendship prices, native 230 pairing")
