from itertools import combinations_with_replacement as C,product
from math import comb
n=12
assert 2*comb(n,2)-7*n==48
assert {d:(d*(d-2))//2 for d in (0,2,4,6,8,10)}=={0:0,2:0,4:4,6:12,8:24,10:40}
num=0
for a,p,b in product(range(5),range(9),range(7)):
 if 2*a+p>8:continue
 e=3*a+2*p+b
 if e%4:continue
 m=6-e//4
 if m<0:continue
 for w in C(range(2,5),m):
  if sum(w)!=16-a-p-b:continue
  num+=1
  assert all(comb(x,2)>=2*x-3 for x in w)
  assert 4*(p+sum(2*x-3 for x in w)-(12-b))==8+a+2*p-b
  assert p+sum(comb(x,2)for x in w)>12-b
assert num and all(6-e//4>=2 for e in range(0,19,4))
for e in range(0,49,4):
 for h in range(5):
  c=12-e//4-3*h
  if c>=0 and h==4:assert (e,c)==(0,0)
assert 12==2*comb(4,2)
assert 14-6 < 12-3
print('PASS',num,'external eight-hit moment profiles all over pair budget; internal e<=18 gives at least two four-hits; four six-hits require 9 units from at most 8; six-hit cap three')
