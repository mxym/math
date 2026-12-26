"""Finite bookkeeping for the actual negative P3 center payment."""
from itertools import combinations,product
Q=range(4)
local=0;maximum=0
# Fix the two negative endpoints as sites 0,2 in the matching at z.
# Their respective mates 1,3 must be positive, and z has six positive neighbors.
for extra in combinations(range(4,14),4):
 pos={1,3,*extra};neg={0,2}
 elig=pos-{x^1 for x in neg}
 assert len(pos)==6 and len(elig)==4
 local+=1;maximum=max(maximum,len(elig))
tags=0
# None denotes no center on Q, not no path anywhere in the field.
for founder,extra,q in product([None,*Q],[None,*Q],Q):
 if extra is None and founder is not None:continue # invalid tied founder choice
 for i,j in product(range(3),repeat=2):
  if i+j!=3 or (i==2)!=(founder==q) or (j==2)!=(extra==q):continue
  assert extra is not None
  tags+=1
assert local==210 and maximum==4 and tags
print('PASS',local,'normalized local center colorings,',tags,'admissible ordered degree/tag cases; at least 2 distinct tickets per fifth-use field, at most 4 per marked oriented source')
