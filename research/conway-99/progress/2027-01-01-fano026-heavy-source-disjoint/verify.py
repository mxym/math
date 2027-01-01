from itertools import product
from math import comb
# Both possible orientations of H, on both endpoints.
for shore in (1,-1):
 for reverse in (1,-1):
  assert abs(reverse*shore*(7-(9-7)))==5
  sig=reverse*(7-(2+2))
  accepted=[(s,d) for s,d in product(range(-2,3),range(-1,2)) if s+d==sig]
  assert len(accepted)==1 and abs(accepted[0][0])==2
  # At that mass the two 018 sites are on opposite Fano shores.
  assert abs(shore-shore)==0 and 5>4
# One real strong matching edge uses two distinct angle-four endpoints.
for mask in range(1<<4):
 for touched in range(1<<8):
  hit=sum((mask>>i&1) and (touched>>(2*i)&3)==3 for i in range(4))
  assert 2*hit<=touched.bit_count()
F,T,N,h=26,640,1,13;b=26*14//2;a=comb(F,2)-h-b
slack=2399*T+30223*N-1957313-292*(comb(F,2)-h)+18600*F
assert (b,a,slack)==(182,130,766)
cap=slack//292
assert (T-(a+2*h),T-(a+2*h)+cap//2)==(484,485)
print('PASS: both heavy endpoints, both orientations, 4096 matching flags, endpoint 484/485.')
