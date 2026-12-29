from itertools import combinations,product
from collections import Counter
from math import comb
C=(0,1,2,3); # p,q,h,z
G=[[23 if i==j else -5 if (i<2)!=(j<2) else 2 for i in C]for j in C]
D=(1,1,0,1)
assert sum(x*y*G[i][j]for i,x in enumerate(D)for j,y in enumerate(D))==53
for c in (0,1):
 v=(1,1,-c,0);assert sum(x*(7*y+4)for x,y in zip(D,v))==26
 assert [2*x-sum(D[j]*(3 if i==j else -1 if (j<2)!=(i<2) else 0)for j in C)for i,x in enumerate(v)]==[0,0,2-2*c,-1]
for s in range(11,17):
 R=53-2*s;assert R+8-6<=33
 if s>=15:assert R-1<=22
 if s==14:assert R-1==24
 if s<=13:assert R-1 in (26,28,30)
for k in range(5):
 for l in range(3):
  s=18-3*k-l
  if s in (11,14,15):assert (k,l,s)in ((1,0,15),(1,1,14),(2,1,11))
X=range(10);X0=frozenset(range(4));n=0
for t in combinations(X,4):
 X1=frozenset(t);k=len(X0&X1);u0=set(X)-X0;u1=set(X)-X1
 for a,b in product(u1,repeat=2):
  l=(a in X0)+(b in X0)
  assert 24-(4+k+len(u0&(u1-{a}))+len(u0&(u1-{b})))==18-3*k-l
  n+=1
assert 16+9+15<3*14 and 4*5>19
assert [m+5-2*3 for m in (6,7,10)]==[5,6,9]
for s in range(11,17):assert all(min(k,s-k)<11 for k in range(s+1))
print('Gram and all',n,'two-hole intersections; three genuine banks 5/6/9; triple needs short 022: PASS')
