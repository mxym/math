from itertools import combinations_with_replacement
from math import ceil,comb
from fractions import Fraction as Q
nshort=[s for s in range(22,100,2)if s!=24]
def short(d,costs):
 return [(n,d-14-n)for n in nshort if d-14-n in costs]
# For four pins e=0, omit Fano with its incompatible restriction to P.
assert short(60,nshort)==[]
assert short(55,range(21,101,2))==[]
assert short(69,[23,25,29,31,33])==[(22,33),(26,29),(30,25),(32,23)]
# For three or more independent-triple splittings at least 1 unpaired crossing fixes cost.
assert [(a,b,69-a-b)for a,b in combinations_with_replacement(nshort,2) if 69-a-b in(23,25,29,31,33)]==[(22,22,25)]
assert 44-2*14==16 and (16,44%7,14%7)==(16,2,0)
assert (9*76-11*16)%7!=0
# z cannot reuse a four-positive triple under another key.
for j,e,m in [(4,0,1),(4,1,1),(4,2,1),(3,1,1),(3,0,5)]:
 assert comb(j,3)*m<=5
assert ceil(Q(4*45240-148302,5))==6532
for e in range(0,5):
 for v in (45240,52328):
  for E in (0,e,2*v):
   u=max(0,4*v-2*E-98406);w=max(0,2*E-49896)
   assert Q(u,5)+Q(w,4)>=Q(4*v-148302,5)
print('PASS: Fano-matching exception, common-cost table, finite radical quotient, all marked weights')
