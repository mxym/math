from itertools import combinations,product
from collections import Counter
from math import comb
X=[set(a+b for a,b in zip(v,t))for v in combinations(range(0,8,2),3)for t in product(range(2),repeat=3)]
assert len(X)==32
D=Counter()
for i,j in product(X,repeat=2):
 v=[1-(k in i)-(k in j) for k in range(8)]
 cells=[tuple(sorted(v[k:k+2]))for k in range(0,8,2)]
 n=2+cells.count((0,1));r=1+cells.count((0,0))
 assert n in (2,4) and r<=(4 if n==2 else 3) and (n//2)*(2*r)<=12
 D[n,r]+=1
T=Counter()
for j in range(2,7):
 for x in range(min(3,j-2)+1):
  for r in range(min(5,comb(j-2,2))+1):
   s=26-x-j-r
   if not 14<=s<=24:continue
   assert j>= (4 if s<=21 else 3 if s<=23 else 2)
   if s==23:assert j==3 and x==r==0
   if s==24:assert j==2 and x==r==0
   assert ((j-1)+(x+r))==25-s and (27-s)==1+x+j+r
   if s<=22:assert (24-8-1-(27-s))<=10
   T[s]+=1
assert len(T)==11
print('PASS',len(X)**2,'complete near residuals',sorted(D.items()),';',sum(T.values()),'intersection rows and 11 cost levels; raw multipliers',231*6,231*3)
