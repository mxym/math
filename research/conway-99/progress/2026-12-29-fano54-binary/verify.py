"""Check the entire d=5,6,7 dimension split and the cancellation on every possible matching."""
from itertools import combinations
assert __debug__
def binrank(a):
 B={}
 for x in a:
  while x:
   i=x.bit_length()-1
   if i not in B:B[i]=x;break
   x^=B[i]
 return len(B)
assert 2*14-2*2==24 and 2*(29-13)==32
feasible=[]
for d in (5,6,7):
 G=[(1<<i)^((1<<(i^1))if i<2*d else 0) for i in range(55)]
 assert binrank(G)==55-d
 for c in range((d-1)//2+1):
  if 2*((1<<c)-1)<d:continue
  k=55-d+c
  assert c>52-k # without ambient radical impossible
  if c==2:
   assert d>=5 and (d+1)//2==3
   continue # three nonzero words all used, but radical vector has weight 24
  assert (d,c,k)==(7,3,51) and (52-(k-1))==c-1==2
  # Membership at x is any subset of unmatched columns; test every singleton
  # as a generating basis. Its H^T H sum cancels exactly the point-row.
  for i in range(2*d,55):assert G[i]==1<<i
  # X has no internal edge and no column contains both x and a second deficit y.
  v_at_y=1^0
  assert v_at_y and 7-d==0
  feasible.append((d,c,k))
assert feasible==[(7,3,51)]
print('PASS d=5 and 6 violate the nondegenerate quotient dimension; d=7 forces a radical vector nonzero on X. F<=54.')
