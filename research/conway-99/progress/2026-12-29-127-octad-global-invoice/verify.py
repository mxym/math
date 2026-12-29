from itertools import combinations
from math import comb
assert (88+27-2*36-33)//2==5
assert 2*comb(7,2)==7*comb(4,2)
# Enumerate the six-endpoint blind sign constraints at a qualifying edge.
hits=[(a,b) for a in range(5) for b in range(5)
      if 0<=6-a<=8-2*a and 0<=6-b<=8-2*b and 12-a-b<=8]
assert hits==[(2,2)] and (8-4)*2==8
for s in range(3):
 for t in range(2):
  b=(4+4-2*s)+(8-2*t)
  assert b==16-2*s-2*t and 10<=b<=16
# Check the three split counts for every H-pair label.
splits=[{0,k} for k in (1,2,3)]
for i,j in combinations(range(8),2):
 a,b=i//2,j//2
 assert sum((a in x)==(b in x) for x in splits)==(3 if a==b else 1)
c=4*6
n=(39*4+c)//2
assert n==90 and n*3//2==135 and n//2==45
assert (135*2//3,45*2//3)==(90,30)
print('PASS three-edge 127 octad cross-invoice: six matched endpoints unique, endpoint q=2, 135/45 payments per octad; 90U/30U.')
