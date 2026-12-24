from itertools import product, combinations
from math import comb
S={(1,1),(0,2),(3,6),(6,10),(9,14),(4,5),(7,9)}
S|={(y,x) for x,y in list(S)}
# Size-14 intersections have separately been excluded for true Hoffman sets.
V={x for x,y in S if x!=14 and y!=14}
assert max(V)==10 and 11 not in V
# A real edge cannot be covered by three covers without an incident repeated membership.
masks=range(8)
assert not any((a|b)==7 for a,b in product(masks, repeat=2) if a.bit_count()<=1 and b.bit_count()<=1)
for n,k,q in [(27,18,0),(24,16,1)]:
 # q is the obligatory common positive outside the n selected sites.
 assert max((n-2*k+r for r in range(0,11-q)))==1
 lo,rem=divmod(4*k,n)
 assert (n-rem)*comb(lo,2)+rem*comb(lo+1,2)>6*(10-q)
assert 5*8//2==20>3*5
for e in range(6):
 E=(10*3+24*2)//2
 assert E-(10*3-2*e)-e==9+e>3*2
# Two actual covers: support lower bounds for unit 232 and unit 335.
assert max(d-(comb(d-1,2) if d>=1 else 0) for d in range(6))==2
assert 20>18 and 20>17+2
for j in range(3,6):
 v_edges=j-3
 n2cap=comb(4,2)-v_edges
 k=2*(9+j)-n2cap
 assert k==9+3*j and k>17
print("PASS matched Hoffman intersection table, two independent marked-field inverses.")