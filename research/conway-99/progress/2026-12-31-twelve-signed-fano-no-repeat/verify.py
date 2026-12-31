from itertools import product
from collections import Counter
from functools import reduce
from operator import xor
roots=range(1,8)
edge=lambda i,j:(i&j).bit_count()%2
assert all(sum(edge(i,j) for j in roots)==4 for i in roots)
census=Counter()
for a in range(128):
 for b in range(128):
  ar=a.bit_count(); assert 0<=ar<=7
  if ar+b.bit_count()!=7:continue
  mismatch=sum((2-edge(i,j))*(((a>>(i-1))^(b>>(j-1)))&1) for i in roots for j in roots)
  for d in (1,5):
   br=5-d
   for z in range(d+1):
    for y in range(br+1):
     t=ar+z+y
     ib=14+4*ar+(2*y-br)//2
     blind=16+t-ib
     assert 2*blind==9-d+2*z-6*ar
     if blind<0:continue
     assert ar<=(9+d)//6
     if d==1:
      assert mismatch>=52 and 4*9+14<mismatch
     else:
      if any(sum(edge(i,j)*((a>>(i-1))&1) for i in roots)%2 for j in roots):continue
      assert ar==0 and mismatch==70 and 14*5-2<70
     census[d]+=1
assert sum(census.values())>0
for t,k in ((4,1),(5,3),(6,5)):
 upper=2*(t*t-3*t+6-3*k)
 xs=76-3*t+2*t*t-14*k
 if t==6:assert upper==18 and [xs-2*r for r in (16,18)]==[28,24]
 else:assert upper==14
print('PASS: 3432 equally split seven-root patterns; all exterior sign populations; surviving signed balances contradict brightness:',dict(sorted(census.items())))
